import sys,time,pygame
from config import *
from level import build_level,WORLD_HEIGHT,WORLD_WIDTH
from camera import Camera
from checkpoint import CheckpointManager

pygame.init()
screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption(TITLE)
clock=pygame.time.Clock()
font=pygame.font.SysFont("arial",24,bold=True)
small=pygame.font.SysFont("arial",16)
platforms,ladders,checkpoints,finish=build_level()
camera=Camera(SCREEN_HEIGHT,WORLD_HEIGHT)
cp=CheckpointManager(checkpoints)
player=pygame.Rect(120,2252,32,48)
vy=0.0
gravity=1700.0
jump=-610.0
speed=260.0
ground=False
climbing=False
won=False
started=time.perf_counter()
finish_time=None
message="Sentuh lentera untuk menyimpan checkpoint."
message_until=0.0

def label(text,x,y,color=(255,255,255),f=font):
    screen.blit(f.render(text,True,color),(x,y))

running=True
while running:
    dt=min(clock.tick(FPS)/1000,0.033)
    now=time.perf_counter()
    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
        if e.type==pygame.KEYDOWN and e.key==pygame.K_r:
            cp.respawn(player); vy=0; won=False; finish_time=None; started=now

    keys=pygame.key.get_pressed()
    locked=cp.locked(now) or won or cp.respawn_at is not None
    if not locked:
        dx=(int(keys[pygame.K_d] or keys[pygame.K_RIGHT])-int(keys[pygame.K_a] or keys[pygame.K_LEFT]))*speed*dt
        player.x=max(0,min(WORLD_WIDTH-player.width,player.x+int(dx)))
        ladder=next((l for l in ladders if player.colliderect(l.inflate(24,0))),None)
        climb=keys[pygame.K_UP] or keys[pygame.K_DOWN] or keys[pygame.K_w] or keys[pygame.K_s]
        if ladder and (climbing or climb):
            climbing=True; vy=0
            if keys[pygame.K_UP] or keys[pygame.K_w]: player.y-=int(LADDER_SPEED*dt)
            if keys[pygame.K_DOWN] or keys[pygame.K_s]: player.y+=int(LADDER_SPEED*dt)
            if keys[pygame.K_SPACE]: climbing=False; vy=jump
        else:
            climbing=False
            if (keys[pygame.K_SPACE] or keys[pygame.K_w]) and ground:
                vy=jump; ground=False
            old_bottom=player.bottom
            vy+=gravity*dt
            player.y+=int(vy*dt)
            ground=False
            landed=None
            if vy>=0:
                for p in platforms:
                    r=p["rect"]
                    if player.right>r.left and player.left<r.right and old_bottom<=r.top<=player.bottom:
                        player.bottom=r.top; vy=0; ground=True; landed=p; break
            if landed: cp.landed(player,landed,now)
            elif not ground: cp.start_fall(player)

        if cp.touch_lantern(player,now):
            message=f"Checkpoint {cp.index} tersimpan!"; message_until=now+2
        if cp.fell_out(player,WORLD_HEIGHT,now):
            message="Jatuh! Respawn di checkpoint."; message_until=now+2
        if player.colliderect(finish):
            won=True; finish_time=now-started
            message=f"FINISH! Waktu {finish_time:.2f} detik"; message_until=now+9999

    # Respawn diproses segera; fade visual berlangsung 0,5 detik.
    if cp.respawn_at is not None:
        cp.respawn(player); vy=0; ground=False; climbing=False
        cp.respawn_at=None

    camera.update(player)
    screen.fill((125,190,225))
    # Parallax background
    par=camera.y*0.18
    pygame.draw.polygon(screen,(105,145,165),[(0,430-par),(220,170-par),(450,430-par)])
    pygame.draw.polygon(screen,(80,125,150),[(350,450-par),(650,130-par),(980,450-par)])
    for p in platforms:
        r=camera.apply(p["rect"])
        col=(75,160,90) if p["tag"]=="SafetyNet" else (100,75,55)
        pygame.draw.rect(screen,col,r,border_radius=5)
        pygame.draw.rect(screen,(175,195,120),(r.x,r.y,r.width,6),border_radius=3)
    for l in ladders:
        r=camera.apply(l)
        pygame.draw.line(screen,(115,75,40),(r.x+6,r.y),(r.x+6,r.bottom),5)
        pygame.draw.line(screen,(115,75,40),(r.right-6,r.y),(r.right-6,r.bottom),5)
        for yy in range(r.y+8,r.bottom,22):
            pygame.draw.line(screen,(190,145,85),(r.x+6,yy),(r.right-6,yy),4)
    for c in checkpoints:
        r=camera.apply(c["rect"])
        pygame.draw.line(screen,(40,40,40),(r.x+8,r.y),(r.x+8,r.bottom),4)
        color=(60,220,100) if c["index"]<=cp.index else (235,190,55)
        pygame.draw.polygon(screen,color,[(r.x+10,r.y+3),(r.x+42,r.y+13),(r.x+10,r.y+24)])
        pygame.draw.circle(screen,(255,190,50),(r.centerx,r.y+35),7)
    fr=camera.apply(finish)
    pygame.draw.line(screen,(40,40,40),(fr.x+8,fr.bottom),(fr.x+8,fr.y-45),4)
    pygame.draw.polygon(screen,(220,50,55),[(fr.x+10,fr.y-43),(fr.x+55,fr.y-30),(fr.x+10,fr.y-17)])
    pr=camera.apply(player)
    pygame.draw.rect(screen,(35,65,180),pr,border_radius=7)
    pygame.draw.circle(screen,(245,205,165),(pr.centerx,pr.y+10),8)
    elapsed=finish_time if finish_time is not None else now-started
    label("MOUNT GIGA 2D",15,12)
    label(f"Checkpoint: {cp.index}/{len(checkpoints)}",15,45,f=small)
    label(f"Waktu: {elapsed:.1f}s",15,66,f=small)
    label("A/D: gerak | SPACE: lompat/lepas | W/S atau panah: panjat | R: reset",15,SCREEN_HEIGHT-25,f=small)
    if now<message_until: label(message,15,95,(255,245,120),small)
    alpha=cp.fade_alpha(now)
    if alpha:
        veil=pygame.Surface((SCREEN_WIDTH,SCREEN_HEIGHT)); veil.fill((0,0,0)); veil.set_alpha(alpha); screen.blit(veil,(0,0))
    if won:
        shade=pygame.Surface((SCREEN_WIDTH,SCREEN_HEIGHT),pygame.SRCALPHA); shade.fill((0,0,0,150)); screen.blit(shade,(0,0))
        label("KAMU MENANG!",365,270,(255,230,80))
        label(f"Waktu tempuh: {finish_time:.2f} detik",350,310,f=small)
    pygame.display.flip()

pygame.quit()
sys.exit()
