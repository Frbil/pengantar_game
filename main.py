"""Mount Giga 2D - Integrasi P1, P2, dan UI/UX P3."""

import time
import pygame
import config
import level
import assets

from player import Player, JUMP_VELOCITY
from camera import Camera
from checkpoint import CheckpointManager
from ui import UI


def main():
    pygame.init()

    # Memuat seluruh aset visual dan audio P5.
    assets.init_audio()
    images = assets.load_all_images()
    sounds = assets.load_all_sounds()
    scaled_cache = {}

    def get_scaled_image(name, size):
        """Menyimpan hasil resize agar tidak dihitung ulang setiap frame."""
        key = (name, size)
        if key not in scaled_cache:
            scaled_cache[key] = pygame.transform.smoothscale(images[name], size)
        return scaled_cache[key]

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
                        assets.play_sound(sounds.get("jump"))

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

                    previous_vy = player.vy
                    player.update(
                        dt, keys, platform_rects
                    )

                    # Suara diputar hanya saat input benar-benar memulai lompatan.
                    if previous_vy >= 0 and player.vy < 0:
                        assets.play_sound(sounds.get("jump"))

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
                    assets.play_sound(sounds.get("checkpoint"))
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

            # Efek suara jatuh diputar saat sistem P2 meminta respawn.
            if cp.respawn_at is not None:
                assets.play_sound(sounds.get("fall"))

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
        screen.blit(images["sky"], (0, 0))

        if state != "MENU":

            # Platform: gambar disesuaikan dengan jenis pijakan.
            platform_asset = {
                "SafetyNet": "platform_safe",
                "Slippery": "platform_slippery",
                "Brittle": "platform_brittle",
            }

            for p in platform_data:
                rect = camera.apply(p["rect"])
                image_key = platform_asset.get(
                    p["tag"], "platform_grass"
                )

                # Visual dibuat sedikit lebih tebal daripada hitbox,
                # tetapi posisi permukaan atas tetap sejajar dengan hitbox.
                visual_size = (rect.width, max(rect.height, 34))
                platform_image = get_scaled_image(image_key, visual_size)
                screen.blit(
                    platform_image,
                    (rect.x, rect.y)
                )

            # Tangga kayu
            for ladder in ladders:
                rect = camera.apply(ladder)
                ladder_image = get_scaled_image(
                    "ladder", (rect.width, rect.height)
                )
                screen.blit(ladder_image, rect.topleft)

            # Lentera checkpoint: menyala jika sudah berhasil diaktifkan.
            for item in checkpoints:
                rect = camera.apply(item["rect"])
                image_key = (
                    "lantern_on"
                    if item["index"] <= cp.index
                    else "lantern_off"
                )
                lantern_image = get_scaled_image(
                    image_key, (rect.width, rect.height)
                )
                screen.blit(lantern_image, rect.topleft)

            # Bendera finish
            finish_rect = camera.apply(finish)
            finish_image = get_scaled_image(
                "finish_flag", (finish_rect.width, finish_rect.height)
            )
            screen.blit(finish_image, finish_rect.topleft)

            # Karakter pemain
            player_rect = camera.apply(player.rect)
            player_image = get_scaled_image(
                "player", (player_rect.width, player_rect.height)
            )
            screen.blit(player_image, player_rect.topleft)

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
