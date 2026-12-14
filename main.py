"""Mount Giga (prototipe 2D). Jalankan: py -V:3.13 main.py"""

import sys

import pygame

import config
import level
from player import Player


def main():
    pygame.init()
    screen = pygame.display.set_mode((config.SCREEN_W, config.SCREEN_H))
    pygame.display.set_caption("Mount Giga - Prototipe")
    clock = pygame.time.Clock()

    platforms = level.build_platforms()
    player = Player(*level.SPAWN)

    running = True
    while running:
        dt = min(clock.tick(config.FPS) / 1000.0, 1 / 30)  # batasi dt agar tidak menembus pijakan

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        player.update(dt, pygame.key.get_pressed(), platforms)

        # Sementara: jatuh jauh = kembali ke awal (nanti diganti checkpoint oleh P2)
        if player.rect.top > config.FALL_LIMIT_Y:
            player.teleport(*level.SPAWN)

        screen.fill(config.COLOR_SKY)
        for p in platforms:
            pygame.draw.rect(screen, config.COLOR_DIRT, p)
            pygame.draw.rect(screen, config.COLOR_GRASS, (p.x, p.y, p.w, 6))
        player.draw(screen)
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
