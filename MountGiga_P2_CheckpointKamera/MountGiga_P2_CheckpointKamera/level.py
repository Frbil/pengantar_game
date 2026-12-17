import pygame

# Koordinat dunia. Format platform: (x,y,w,h,tag)
PLATFORMS = [
 (0,2300,960,100,"Normal"), (80,2020,260,24,"Normal"),
 (540,1770,300,24,"SafetyNet"), (130,1510,280,24,"Normal"),
 (560,1250,300,24,"Normal"), (100,990,280,24,"SafetyNet"),
 (540,730,300,24,"Normal"), (140,470,280,24,"Normal"),
 (380,220,300,24,"Normal")
]
# Tangga: (x, y_atas, y_bawah, lebar)
LADDERS = [(300,1780,2020,42),(570,1274,1770,42),(320,1014,1510,42),
           (570,754,1250,42),(300,494,990,42),(510,244,730,42)]
# Checkpoint: (x,y,indeks), y = dasar lentera
CHECKPOINTS = [(600,1740,1),(180,1480,2),(650,1220,3),(200,960,4),(650,700,5)]
# Finish: (x,y,w,h)
FINISH = (490,150,70,70)
WORLD_WIDTH, WORLD_HEIGHT = 960, 2400

def build_level():
    platforms=[{"rect":pygame.Rect(x,y,w,h),"tag":tag} for x,y,w,h,tag in PLATFORMS]
    ladders=[pygame.Rect(x,top,w,bottom-top) for x,top,bottom,w in LADDERS]
    checkpoints=[{"rect":pygame.Rect(x-12,y-48,34,48),"x":x,"y":y,"index":i}
                 for x,y,i in CHECKPOINTS]
    return platforms,ladders,checkpoints,pygame.Rect(*FINISH)
