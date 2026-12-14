"""Pemain: gerak kiri-kanan, lompat, gravitasi, tabrakan dengan pijakan."""

import math

import pygame

import config

# Kecepatan awal lompat agar tinggi lompat = JUMP_HEIGHT: v = sqrt(2 * g * h).
# Suku kedua mengoreksi galat integrasi per frame (tanpa ini lompat ~4 px lebih rendah).
JUMP_VELOCITY = math.sqrt(2 * config.GRAVITY * config.JUMP_HEIGHT) + config.GRAVITY / (2 * config.FPS)


class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, config.PLAYER_W, config.PLAYER_H)
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        self.vx = 0.0
        self.vy = 0.0
        self.on_ground = False
        self.coyote = 0.0
        self._jump_was_held = False

    def teleport(self, x, y):
        """Pindahkan pemain dan reset kecepatan (dipakai untuk respawn)."""
        self.x, self.y = float(x), float(y)
        self.rect.topleft = (round(self.x), round(self.y))
        self.vx = self.vy = 0.0
        self.on_ground = False

    def update(self, dt, keys, platforms):
        self._handle_input(dt, keys)

        self.vy += config.GRAVITY * dt

        # Gerak horizontal, lalu cek tabrakan
        self.x += self.vx * dt
        self.rect.x = round(self.x)
        for p in platforms:
            if self.rect.colliderect(p):
                if self.vx > 0:
                    self.rect.right = p.left
                elif self.vx < 0:
                    self.rect.left = p.right
                self.x = float(self.rect.x)

        # Gerak vertikal, lalu cek tabrakan
        self.y += self.vy * dt
        self.rect.y = round(self.y)
        self.on_ground = False
        for p in platforms:
            if self.rect.colliderect(p):
                if self.vy > 0:
                    self.rect.bottom = p.top
                    self.on_ground = True
                elif self.vy < 0:
                    self.rect.top = p.bottom
                self.vy = 0.0
                self.y = float(self.rect.y)

    def _handle_input(self, dt, keys):
        direction = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            direction -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            direction += 1
        self.vx = direction * config.WALK_SPEED

        # Coyote time: masih boleh lompat sesaat setelah meninggalkan tepi
        if self.on_ground:
            self.coyote = config.COYOTE_TIME
        else:
            self.coyote = max(0.0, self.coyote - dt)

        jump_held = keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]
        if jump_held and not self._jump_was_held and self.coyote > 0:
            self.vy = -JUMP_VELOCITY
            self.coyote = 0.0
        self._jump_was_held = bool(jump_held)

    def draw(self, surface):
        pygame.draw.rect(surface, config.COLOR_PLAYER, self.rect)
