"""Data level. File ini milik P4 (Level Designer) setelah serah terima.

Format: tiap pijakan berupa (x, y, lebar, tinggi) dalam piksel.
Level uji ini hanya untuk mencoba gerak dan lompat.
Aturan GDD Zona 1: celah <= 5 stud (50 px), lebar pijakan >= 6 stud (60 px).
"""

import pygame

SPAWN = (60, 440)

_PLATFORMS = [
    (0, 500, 300, 40),     # tanah awal
    (350, 450, 100, 16),
    (500, 400, 100, 16),
    (650, 350, 100, 16),
    (800, 300, 120, 16),
]


def build_platforms():
    return [pygame.Rect(*p) for p in _PLATFORMS]
