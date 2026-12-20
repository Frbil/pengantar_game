"""Level lengkap Zona 1 (P4: Level Designer) - Mount Giga 2D Prototype.
Semua koordinat world dalam piksel.
Rentang pendakian: y=3900 (0 m) -> y=300 (800 m), tinggi total world 4000 px.
Semua pijakan dihitung tanpa overlap horizontal (celah 30-35 px) agar
ruang lompat selalu terbuka penuh dari awal sampai Camp A.
"""
import pygame

WORLD_WIDTH, WORLD_HEIGHT = 960, 4000
SPAWN = (60, 3864)

PLATFORMS = [
    # --- SEGMEN 0 -> CP1 (0-100 m): Lantai dasar utuh, naik kanan lalu kiri ---
    (0, 3900, 960, 60, "Normal"),            # Lantai tanah dasar utuh
    (0, 3960, 960, 40, "SafetyNet"),         # Pengaman paling bawah

    (180, 3850, 180, 16, "Normal"),          # 180..360
    (395, 3800, 180, 16, "Normal"),          # 395..575 (celah 35)
    (610, 3750, 140, 16, "Normal"),          # 610..750 (celah 35)
    (780, 3700, 160, 16, "SafetyNet"),       # 780..940 (celah 30, belok kiri)
    (570, 3650, 180, 16, "Normal"),          # 570..750 (celah 30)
    (360, 3600, 180, 16, "Normal"),          # 360..540 (celah 30)
    (150, 3550, 180, 16, "Normal"),          # 150..330 (celah 30)
    (360, 3500, 180, 16, "Normal"),          # 360..540 (celah 30, tanpa overlap)
    (570, 3450, 260, 16, "SafetyNet"),       # 570..830 (CP 1, ruang terbuka)

    # --- SEGMEN CP1 -> CP2 (100-200 m): Tangga lega di kanan CP1, lalu ke kiri ---
    (670, 3300, 210, 16, "Normal"),          # 670..880 (atas tangga, plong)
    (465, 3250, 175, 16, "Normal"),          # 465..640 (celah 30)
    (260, 3200, 175, 16, "Normal"),          # 260..435 (celah 30)
    (50, 3150, 180, 16, "SafetyNet"),        # 50..230 (celah 30, belok kanan)
    (260, 3100, 175, 16, "Normal"),          # 260..435 (celah 30)
    (465, 3050, 175, 16, "Normal"),          # 465..640 (celah 30)
    (670, 3000, 250, 16, "SafetyNet"),       # 670..920 (CP 2, ruang terbuka)

    # --- SEGMEN CP2 -> CP3 (200-300 m): Menyapu kiri, belok kanan ---
    (465, 2950, 175, 16, "Normal"),          # 465..640 (celah 30)
    (260, 2900, 175, 16, "Normal"),          # 260..435 (celah 30)
    (50, 2850, 180, 16, "Normal"),           # 50..230 (celah 30)
    (260, 2800, 190, 16, "SafetyNet"),       # 260..450 (celah 30, belok kanan)
    (480, 2750, 170, 16, "Normal"),          # 480..650 (celah 30)
    (680, 2700, 200, 16, "Normal"),          # 680..880 (celah 30, belok kiri)
    (480, 2650, 170, 16, "Normal"),          # 480..650 (celah 30)
    (280, 2600, 170, 16, "Normal"),          # 280..450 (celah 30)
    (40, 2550, 210, 16, "SafetyNet"),        # 40..250 (CP 3, ruang terbuka)

    # --- SEGMEN CP3 -> CP4 (300-400 m): Tangga lega di kiri CP3, lalu ke kanan ---
    (40, 2400, 210, 16, "Normal"),           # 40..250 (atas tangga, plong)
    (280, 2350, 170, 16, "Normal"),          # 280..450 (celah 30)
    (480, 2300, 170, 16, "Normal"),          # 480..650 (celah 30)
    (680, 2250, 220, 16, "SafetyNet"),       # 680..900 (celah 30, belok kiri)
    (480, 2200, 170, 16, "Normal"),          # 480..650 (celah 30)
    (280, 2150, 170, 16, "Normal"),          # 280..450 (celah 30)
    (40, 2100, 210, 16, "SafetyNet"),        # 40..250 (CP 4, ruang terbuka)

    # --- SEGMEN CP4 -> CP5 (400-500 m): Menyapu kanan, belok kiri ---
    (280, 2050, 170, 16, "Normal"),          # 280..450 (celah 30)
    (480, 2000, 170, 16, "Normal"),          # 480..650 (celah 30)
    (680, 1950, 200, 16, "Normal"),          # 680..880 (celah 30, belok kiri)
    (480, 1900, 170, 16, "SafetyNet"),       # 480..650 (celah 30)
    (280, 1850, 170, 16, "Normal"),          # 280..450 (celah 30)
    (50, 1800, 200, 16, "Normal"),           # 50..250 (celah 30, belok kanan)
    (280, 1750, 170, 16, "Normal"),          # 280..450 (celah 30)
    (480, 1700, 170, 16, "Normal"),          # 480..650 (celah 30)
    (680, 1650, 240, 16, "SafetyNet"),       # 680..920 (CP 5, ruang terbuka)

    # --- SEGMEN CP5 -> CP6 (500-600 m): Tantangan pijakan 155 px ---
    (490, 1600, 155, 16, "Normal"),          # 490..645 (celah 35)
    (300, 1550, 155, 16, "Normal"),          # 300..455 (celah 35)
    (110, 1500, 155, 16, "Normal"),          # 110..265 (celah 35, belok kanan)
    (300, 1450, 200, 16, "SafetyNet"),       # 300..500 (celah 35)
    (535, 1400, 155, 16, "Normal"),          # 535..690 (celah 35)
    (725, 1350, 175, 16, "Normal"),          # 725..900 (celah 35, belok kiri)
    (535, 1300, 155, 16, "Normal"),          # 535..690 (celah 35)
    (345, 1250, 155, 16, "Normal"),          # 345..500 (celah 35)
    (60, 1200, 250, 16, "SafetyNet"),        # 60..310 (CP 6, ruang terbuka)

    # --- SEGMEN CP6 -> CP7 (600-700 m): Tangga lega di kanan CP6 ---
    (250, 1050, 210, 16, "Normal"),          # 250..460 (atas tangga, plong)
    (495, 1000, 160, 16, "Normal"),          # 495..655 (celah 35)
    (690, 950, 210, 16, "SafetyNet"),        # 690..900 (celah 35, belok kiri)
    (495, 900, 160, 16, "Normal"),           # 495..655 (celah 35)
    (300, 850, 160, 16, "Normal"),           # 300..460 (celah 35)
    (60, 800, 205, 16, "Normal"),            # 60..265 (celah 35, belok kanan)
    (300, 750, 230, 16, "SafetyNet"),        # 300..530 (CP 7, ruang terbuka)

    # --- SEGMEN CP7 -> CAMP A (700-800 m): Area santai menuju finish ---
    (565, 700, 175, 16, "Normal"),           # 565..740 (celah 35)
    (770, 650, 160, 16, "Normal"),           # 770..930 (celah 30, belok kiri)
    (565, 600, 175, 16, "Normal"),           # 565..740 (celah 30)
    (320, 550, 215, 16, "SafetyNet"),        # 320..535 (celah 30)
    (110, 500, 180, 16, "Normal"),           # 110..290 (celah 30, belok kanan)
    (320, 450, 150, 16, "Normal"),           # 320..470 (celah 30)
    (500, 400, 150, 16, "Normal"),           # 500..650 (celah 30, belok kiri)
    (280, 350, 190, 16, "Normal"),           # 280..470 (celah 30)
    (500, 300, 340, 28, "Normal"),           # 500..840 (Camp A & finish)
]

# Format: (x, top, bottom, width)
LADDERS = [
    # Tangga tutorial CP1 -> CP2 (bersambung lurus di kanan CP1)
    (780, 3300, 3450, 42),
    # Tangga kombinasi CP3 -> CP4 (bersambung lurus di kiri CP3)
    (45, 2400, 2550, 42),
    # Tangga CP6 -> CP7 (bersambung lurus di kanan CP6)
    (260, 1050, 1200, 42),
]

# Total 8 checkpoint: 7 lentera + Camp A (semua di ruang terbuka)
CHECKPOINTS = [
    (690, 3450, 1),   # Lentera 1
    (790, 3000, 2),   # Lentera 2
    (160, 2550, 3),   # Lentera 3
    (140, 2100, 4),   # Lentera 4
    (800, 1650, 5),   # Lentera 5
    (160, 1200, 6),   # Lentera 6
    (415, 750, 7),    # Lentera 7
    (640, 300, 8),    # Camp A (~800 m)
]

# Bendera finish di area aman Camp A
FINISH = (740, 230, 55, 70)


def build_level():
    platforms = [{"rect": pygame.Rect(x, y, w, h), "tag": tag} for x, y, w, h, tag in PLATFORMS]
    ladders = [pygame.Rect(x, top, w, bottom - top) for x, top, bottom, w in LADDERS]
    checkpoints = [
        {"rect": pygame.Rect(x - 14, y - 48, 36, 48), "x": x, "y": y, "index": i}
        for x, y, i in CHECKPOINTS
    ]
    return platforms, ladders, checkpoints, pygame.Rect(*FINISH)