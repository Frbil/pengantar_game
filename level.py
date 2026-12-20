"""Level uji P2. Semua koordinat world dalam piksel."""
import pygame

SPAWN = (60, 2264)
# Zig-zag memaksa lompatan antarpijakan; satu tangga melayani sekitar lima kenaikan.
_STEP_X = [
    100, 235, 100, 235, 100,
    235, 100, 235, 100, 235, 235,
    100, 235, 100, 235, 100, 100,
    235, 100, 235, 100, 235, 235,
    100, 235, 100, 235, 100, 100,
    235, 100, 235, 100, 235, 235,
    100, 235, 100, 235, 100,
]
PLATFORMS = [(0, 2300, 260, 40, "Normal")] + [
    (x, 2300 - 55 * step, 100, 16,
     "SafetyNet" if step in (6, 12, 18, 24, 30) else "Normal")
    for step, x in enumerate(_STEP_X, start=1)
]

# Tangga ditempatkan per kelompok; di antaranya pemain harus melompat ke kelompok berikutnya.
LADDERS = [
    (124, 2025, 2300, 42),
    (254, 1695, 1970, 42),
    (124, 1365, 1640, 42),
    (254, 1035, 1310, 42),
    (124, 705, 980, 42),
    (254, 375, 650, 42),
]

CHECKPOINTS = [
    (125, 2025, 1),
    (260, 1695, 2),
    (125, 1365, 3),
    (260, 1035, 4),
    (125, 705, 5),
]
FINISH = (120, 30, 60, 70)
WORLD_WIDTH, WORLD_HEIGHT = 960, 2400

def build_level():
    platforms = [{"rect": pygame.Rect(x, y, w, h), "tag": tag} for x, y, w, h, tag in PLATFORMS]
    ladders = [pygame.Rect(x, top, w, bottom-top) for x, top, bottom, w in LADDERS]
    checkpoints = [{"rect": pygame.Rect(x-14, y-48, 36, 48), "x": x, "y": y, "index": i} for x, y, i in CHECKPOINTS]
    return platforms, ladders, checkpoints, pygame.Rect(*FINISH)
