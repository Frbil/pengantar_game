"""Mount Giga 2D: integrasi P2 di atas Player/config P1."""
import sys, time, pygame
import config, level
from player import Player
from player import JUMP_VELOCITY
from camera import Camera
from checkpoint import CheckpointManager

def main():
    pygame.init()
    screen = pygame.display.set_mode((config.SCREEN_W, config.SCREEN_H))
    pygame.display.set_caption("Mount Giga 2D - P2")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("arial", 22, bold=True)
    small = pygame.font.SysFont("arial", 15)
    platform_data, ladders, checkpoints, finish = level.build_level()
    platform_rects = [p["rect"] for p in platform_data]
    player = Player(*level.SPAWN)
    camera = Camera(config.SCREEN_H, level.WORLD_HEIGHT)
    cp = CheckpointManager(checkpoints, level.SPAWN)
    climbing = False
    won = False
    started = time.perf_counter()
    finish_time = None
    message = "Naik melalui tangga. A/D bergerak, W/S memanjat."
    message_until = started + 4
    running = True

    while running:
        dt = min(clock.tick(config.FPS)/1000.0, 1/30)
        now = time.perf_counter()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                cp.respawn(player)
                climbing = False
                won = False
                finish_time = None
                started = now

        keys = pygame.key.get_pressed()
        locked = cp.locked(now) or won or cp.respawn_at is not None
        if not locked:
            # Cari tangga yang menyentuh/berdekatan dengan pemain.
            nearby_ladders = [l for l in ladders if player.rect.colliderect(l.inflate(24, 12))]
            ladder = min(nearby_ladders, key=lambda l: abs(player.rect.centery-l.centery)) if nearby_ladders else None
            up = keys[pygame.K_w] or keys[pygame.K_UP]
            down = keys[pygame.K_s] or keys[pygame.K_DOWN]
            climb_input = up or down
            if ladder and (climbing or climb_input):
                climbing = True
                player.vx = 0
                player.vy = 0
                # Snap ke tengah tangga agar tidak terlepas saat memanjat.
                player.x = float(ladder.centerx-player.rect.width//2)
                direction = int(down)-int(up)
                new_y = player.y + direction*config.LADDER_SPEED*dt
                min_y = ladder.top-player.rect.height
                max_y = ladder.bottom-player.rect.height
                player.y = max(min_y, min(max_y, new_y))
                player.rect.topleft = (round(player.x), round(player.y))
                player.on_ground = False
                if keys[pygame.K_SPACE]:
                    climbing = False
                    player.vy = -JUMP_VELOCITY
                    player._jump_was_held = True
                elif player.y <= min_y + config.LADDER_SNAP_PX:
                    # Ratakan kaki pemain ke permukaan agar bisa langsung berjalan.
                    player.y = float(min_y)
                    player.rect.y = min_y
                    climbing = False
                    player.on_ground = True
                    player.vy = 0
                elif player.y >= max_y-0.5:
                    climbing = False
                    player.on_ground = True
                    player.vy = 0
            else:
                climbing = False
                was_ground = player.on_ground
                player.update(dt, keys, platform_rects)
                # Catat jarak jatuh hanya ketika pemain bergerak turun.
                if not player.on_ground and player.vy > 0:
                    cp.begin_fall(player.rect.bottom)
                    cp.track_fall(player.rect.bottom)
                elif player.on_ground and not was_ground:
                    landed = next((p for p in platform_data if player.rect.bottom == p["rect"].top and player.rect.right > p["rect"].left and player.rect.left < p["rect"].right), None)
                    if landed:
                        cp.landed(landed, now)

            if cp.touch_lantern(player.rect, now):
                message = f"Checkpoint {cp.index} tersimpan!"
                message_until = now+2
            if cp.fell_out(player.rect, level.WORLD_HEIGHT, now):
                message = "Jatuh! Kembali ke checkpoint."
                message_until = now+2
            if player.rect.colliderect(finish):
                won = True
                finish_time = now-started
                message = f"FINISH! Waktu {finish_time:.2f} detik"
                message_until = now+9999

        if cp.respawn_at is not None:
            cp.respawn(player)
            cp.respawn_at = None
            climbing = False

        camera.update(player.rect)
        screen.fill(config.COLOR_SKY)
        par = camera.y*0.18
        pygame.draw.polygon(screen, (105,145,165), [(0,430-par),(220,170-par),(450,430-par)])
        pygame.draw.polygon(screen, (80,125,150), [(350,450-par),(650,130-par),(980,450-par)])
        for p in platform_data:
            r = camera.apply(p["rect"])
            color = (75,160,90) if p["tag"] == "SafetyNet" else config.COLOR_DIRT
            pygame.draw.rect(screen, color, r, border_radius=4)
            pygame.draw.rect(screen, config.COLOR_GRASS, (r.x,r.y,r.width,5), border_radius=2)
        for ladder in ladders:
            r = camera.apply(ladder)
            pygame.draw.line(screen,(115,75,40),(r.x+6,r.y),(r.x+6,r.bottom),4)
            pygame.draw.line(screen,(115,75,40),(r.right-6,r.y),(r.right-6,r.bottom),4)
            for yy in range(r.y+8,r.bottom,18):
                pygame.draw.line(screen,(190,145,85),(r.x+6,yy),(r.right-6,yy),3)
        for item in checkpoints:
            r = camera.apply(item["rect"])
            col = (60,220,100) if item["index"] <= cp.index else (235,190,55)
            pygame.draw.line(screen,(40,40,40),(r.x+8,r.y),(r.x+8,r.bottom),3)
            pygame.draw.polygon(screen,col,[(r.x+10,r.y+3),(r.x+38,r.y+13),(r.x+10,r.y+23)])
            pygame.draw.circle(screen,(255,190,50),(r.centerx,r.y+35),6)
        fr = camera.apply(finish)
        pygame.draw.line(screen,(40,40,40),(fr.x+8,fr.bottom),(fr.x+8,fr.y-35),4)
        pygame.draw.polygon(screen,(220,50,55),[(fr.x+10,fr.y-33),(fr.x+50,fr.y-22),(fr.x+10,fr.y-11)])
        pr = camera.apply(player.rect)
        pygame.draw.rect(screen,config.COLOR_PLAYER,pr,border_radius=5)
        elapsed = finish_time if finish_time is not None else now-started
        screen.blit(font.render("MOUNT GIGA 2D",True,(255,255,255)),(14,10))
        screen.blit(small.render(f"Checkpoint: {cp.index}/{len(checkpoints)}   Waktu: {elapsed:.1f}s",True,(255,255,255)),(14,40))
        screen.blit(small.render("A/D atau panah: gerak | SPACE: lompat/lepas | W/S atau atas/bawah: panjat | R: reset",True,(255,255,255)),(14,config.SCREEN_H-24))
        if now < message_until:
            screen.blit(small.render(message,True,(255,245,120)),(14,66))
        alpha = cp.fade_alpha(now)
        if alpha:
            veil=pygame.Surface((config.SCREEN_W,config.SCREEN_H)); veil.fill((0,0,0)); veil.set_alpha(alpha); screen.blit(veil,(0,0))
        if won:
            shade=pygame.Surface((config.SCREEN_W,config.SCREEN_H),pygame.SRCALPHA); shade.fill((0,0,0,150)); screen.blit(shade,(0,0))
            screen.blit(font.render("KAMU MENANG!",True,(255,230,80)),(365,config.SCREEN_H//2-20))
            screen.blit(small.render(f"Waktu tempuh: {finish_time:.2f} detik",True,(255,255,255)),(365,config.SCREEN_H//2+15))
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
