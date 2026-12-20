"""Semua angka balancing ada di sini (sumber: GDD Mount Giga, Lampiran C).

Skala prototipe: 1 stud = 10 piksel.
Ubah angka di file ini saja, jangan menulis angka langsung di file lain.
"""

STUD = 10  # piksel per stud

# --- Layar ---
SCREEN_W = 960
SCREEN_H = 540
FPS = 60

# --- Pemain (GDD Bab 3.5, Mekanik 2) ---
WALK_SPEED = 16 * STUD          # 160 px/detik
JUMP_HEIGHT = 7.2 * STUD        # 72 px
GRAVITY = 196.2 * STUD          # 1962 px/detik^2
COYOTE_TIME = 0.1               # detik
PLAYER_W = 24
PLAYER_H = 36

# --- Jatuh (sementara, nanti diganti sistem checkpoint oleh P2) ---
FALL_LIMIT_Y = SCREEN_H + 200   # di bawah ini dianggap jatuh

# --- Warna (palet Zona 1, GDD Bab 6.2) ---
COLOR_SKY = (135, 190, 230)
COLOR_GRASS = (76, 140, 74)     # #4C8C4A
COLOR_DIRT = (122, 92, 58)      # #7A5C3A
COLOR_PLAYER = (255, 200, 0)

# --- Checkpoint dan tangga (GDD Mount Giga) ---
SAFE_FALL_PX = 400             # Ambang jatuh aman: 40 stud
STUN_FALL_PX = 1200            # Ambang gagal: 120 stud
STUN_SECONDS = 1.0
CHECKPOINT_DEBOUNCE = 0.5
RESPAWN_FADE = 0.5
LADDER_SPEED = 80              # Kecepatan panjat: 8 stud/detik

# Toleransi snap puncak tangga agar pemain tidak tersangkut di bibir pijakan.
LADDER_SNAP_PX = 4
