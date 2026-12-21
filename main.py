
"""Mount Giga 2D - Integrasi P1, P2, dan UI/UX P3."""

import time
import pygame
import config
import level

from player import Player, JUMP_VELOCITY
from camera import Camera
from checkpoint import CheckpointManager
from ui import UI


def main():
    pygame.init()

    screen = pygame.display.set_mode(
        (config.SCREEN_W, config.SCREEN_H)
    )
    pygame.display.set_caption("Mount Giga 2D")

    clock = pygame.time.Clock()
    ui = UI()
    message_font = pygame.font.SysFont("arial", 18)

    platform_data, ladders, checkpoints, finish = level.build_level()
    platform_rects = [p["rect"] for p in platform_data]

    # Tinggi level dihitung dari spawn sampai area finish.
    level_height_px = max(
        1,
        level.SPAWN[1] - (finish.bottom - config.PLAYER_H)
    )

    def create_run():
        new_player = Player(*level.SPAWN)
        new_camera = Camera(config.SCREEN_H, level.WORLD_HEIGHT)
        new_cp = CheckpointManager(checkpoints, level.SPAWN)
        return new_player, new_camera, new_cp

    player, camera, cp = create_run()

    # Status layar: MENU, PLAYING, PAUSED, RESULT
    state = "MENU"

    climbing = False
    started = 0.0
    pause_started = 0.0
    finish_time = None

    message = ""
    message_until = 0.0

    running = True

    while running:
        dt = min(clock.tick(config.FPS) / 1000.0, 1 / 30)
        now = time.perf_counter()

        # =========================
        # 1. MENERIMA INPUT
        # =========================
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:

                    if state == "PLAYING":
                        state = "PAUSED"
                        pause_started = now

                    elif state == "PAUSED":
                        started += now - pause_started
                        state = "PLAYING"

            # Klik tombol menu
            if state in ("MENU", "PAUSED", "RESULT"):
                action = ui.handle_menu_click(event, state)

                if action == "QUIT":
                    running = False

                elif action == "PLAYING":
                    if state == "MENU":
                        player, camera, cp = create_run()
                        climbing = False
                        finish_time = None
                        started = now
                    else:
                        started += now - pause_started

                    state = "PLAYING"

                elif action == "RESTART":
                    player, camera, cp = create_run()
                    climbing = False
                    finish_time = None
                    started = now
                    state = "PLAYING"

                elif action == "MENU":
                    state = "MENU"
                    climbing = False

            # Tombol reset HUD hanya aktif saat bermain
            if state == "PLAYING":
                ui.handle_reset_event(event)

        # =========================
        # 2. LOGIKA PERMAINAN
        # =========================
        if state == "PLAYING":

            keys = pygame.key.get_pressed()

            locked = (
                cp.locked(now)
                or cp.respawn_at is not None
            )

            if not locked:

                nearby_ladders = [
                    ladder for ladder in ladders
                    if player.rect.colliderect(
                        ladder.inflate(24, 12)
                    )
                ]

                ladder = (
                    min(
                        nearby_ladders,
                        key=lambda item: abs(
                            player.rect.centery - item.centery
                        )
                    )
                    if nearby_ladders else None
                )

                up = keys[pygame.K_w] or keys[pygame.K_UP]
                down = keys[pygame.K_s] or keys[pygame.K_DOWN]
                climb_input = up or down

                if ladder and (climbing or climb_input):

                    climbing = True
                    player.vx = 0
                    player.vy = 0

                    player.x = float(
                        ladder.centerx - player.rect.width // 2
                    )

                    direction = int(down) - int(up)

                    new_y = (
                        player.y
                        + direction * config.LADDER_SPEED * dt
                    )

                    min_y = ladder.top - player.rect.height
                    max_y = ladder.bottom - player.rect.height

                    player.y = max(
                        min_y,
                        min(max_y, new_y)
                    )

                    player.rect.topleft = (
                        round(player.x),
                        round(player.y)
                    )

                    player.on_ground = False

                    if keys[pygame.K_SPACE]:
                        climbing = False
                        player.vy = -JUMP_VELOCITY
                        player._jump_was_held = True

                    elif player.y <= min_y + config.LADDER_SNAP_PX:
                        player.y = float(min_y)
                        player.rect.y = min_y
                        climbing = False
                        player.on_ground = True
                        player.vy = 0

                    elif player.y >= max_y - 0.5:
                        climbing = False
                        player.on_ground = True
                        player.vy = 0

                else:
                    climbing = False

                    was_ground = player.on_ground

                    player.update(
                        dt, keys, platform_rects
                    )

                    if not player.on_ground and player.vy > 0:
                        cp.begin_fall(player.rect.bottom)
                        cp.track_fall(player.rect.bottom)

                    elif player.on_ground and not was_ground:

                        landed = next(
                            (
                                p for p in platform_data
                                if player.rect.bottom == p["rect"].top
                                and player.rect.right > p["rect"].left
                                and player.rect.left < p["rect"].right
                            ),
                            None
                        )

                        if landed:
                            cp.landed(landed, now)

                # Checkpoint
                if cp.touch_lantern(player.rect, now):
                    message = f"Checkpoint {cp.index} tersimpan!"
                    message_until = now + 2

                # Jatuh
                if cp.fell_out(
                    player.rect, level.WORLD_HEIGHT, now
                ):
                    message = "Jatuh! Kembali ke checkpoint."
                    message_until = now + 2

                # Finish
                if player.rect.colliderect(finish):
                    finish_time = now - started
                    state = "RESULT"

            # Respawn otomatis dari sistem P2
            if cp.respawn_at is not None:
                cp.respawn(player)
                cp.respawn_at = None
                climbing = False

            # Tombol reset harus ditahan selama 1 detik
            if ui.reset_completed():
                cp.respawn(player)
                climbing = False
                message = "Pemain kembali ke checkpoint!"
                message_until = now + 2

            camera.update(player.rect)

        # =========================
        # 3. GAMBAR LAYAR
        # =========================
        screen.fill(config.COLOR_SKY)

        if state != "MENU":

            par = camera.y * 0.18

            pygame.draw.polygon(
                screen,
                (105, 145, 165),
                [(0, 430-par), (220, 170-par), (450, 430-par)]
            )

            pygame.draw.polygon(
                screen,
                (80, 125, 150),
                [(350, 450-par), (650, 130-par), (980, 450-par)]
            )

            # Platform
            for p in platform_data:
                rect = camera.apply(p["rect"])

                color = (
                    (75, 160, 90)
                    if p["tag"] == "SafetyNet"
                    else config.COLOR_DIRT
                )

                pygame.draw.rect(
                    screen, color, rect, border_radius=4
                )

                pygame.draw.rect(
                    screen,
                    config.COLOR_GRASS,
                    (rect.x, rect.y, rect.width, 5),
                    border_radius=2
                )

            # Tangga
            for ladder in ladders:
                rect = camera.apply(ladder)

                pygame.draw.line(
                    screen, (115, 75, 40),
                    (rect.x+6, rect.y),
                    (rect.x+6, rect.bottom), 4
                )

                pygame.draw.line(
                    screen, (115, 75, 40),
                    (rect.right-6, rect.y),
                    (rect.right-6, rect.bottom), 4
                )

                for yy in range(rect.y+8, rect.bottom, 18):
                    pygame.draw.line(
                        screen, (190, 145, 85),
                        (rect.x+6, yy),
                        (rect.right-6, yy), 3
                    )

            # Checkpoint
            for item in checkpoints:
                rect = camera.apply(item["rect"])

                color = (
                    (60, 220, 100)
                    if item["index"] <= cp.index
                    else (235, 190, 55)
                )

                pygame.draw.line(
                    screen, (40, 40, 40),
                    (rect.x+8, rect.y),
                    (rect.x+8, rect.bottom), 3
                )

                pygame.draw.polygon(
                    screen, color,
                    [
                        (rect.x+10, rect.y+3),
                        (rect.x+38, rect.y+13),
                        (rect.x+10, rect.y+23)
                    ]
                )

                pygame.draw.circle(
                    screen, (255, 190, 50),
                    (rect.centerx, rect.y+35), 6
                )

            # Garis finish
            finish_rect = camera.apply(finish)

            pygame.draw.line(
                screen, (40, 40, 40),
                (finish_rect.x+8, finish_rect.bottom),
                (finish_rect.x+8, finish_rect.y-35), 4
            )

            pygame.draw.polygon(
                screen, (220, 50, 55),
                [
                    (finish_rect.x+10, finish_rect.y-33),
                    (finish_rect.x+50, finish_rect.y-22),
                    (finish_rect.x+10, finish_rect.y-11)
                ]
            )

            # Pemain
            player_rect = camera.apply(player.rect)

            pygame.draw.rect(
                screen,
                config.COLOR_PLAYER,
                player_rect,
                border_radius=5
            )

            # Waktu dan altimeter
            elapsed = (
                finish_time
                if finish_time is not None
                else max(0, now - started)
            )

            # Altimeter: target 800 meter di area finish.
            altitude = (
                (level.SPAWN[1] - player.rect.y)
                / level_height_px
                * 800
            )

            ui.draw_hud(
                screen,
                altitude,
                cp.index,
                len(checkpoints),
                "Zona 1",
                elapsed
            )

            # Pesan checkpoint / jatuh
            if now < message_until:
                text = message_font.render(
                    message, True, (255, 245, 120)
                )
                screen.blit(text, (14, 95))

            # Efek respawn P2
            alpha = cp.fade_alpha(now)

            if alpha:
                veil = pygame.Surface(
                    (config.SCREEN_W, config.SCREEN_H)
                )
                veil.fill((0, 0, 0))
                veil.set_alpha(alpha)
                screen.blit(veil, (0, 0))

        # =========================
        # 4. MENU DAN HASIL
        # =========================
        if state == "MENU":
            ui.draw_menu(screen)

        elif state == "PAUSED":
            ui.draw_pause(screen)

        elif state == "RESULT":
            ui.draw_result(screen, finish_time)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
