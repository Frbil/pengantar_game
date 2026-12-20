"""Semua angka balancing game Mount Giga 2D."""

STUD = 10

# =========================
# LAYAR
# =========================
SCREEN_W = 960
SCREEN_H = 540
FPS = 60

# =========================
# PEMAIN P1
# =========================
WALK_SPEED = 16 * STUD
JUMP_HEIGHT = 7.2 * STUD
GRAVITY = 196.2 * STUD
COYOTE_TIME = 0.1

PLAYER_W = 24
PLAYER_H = 36

FALL_LIMIT_Y = SCREEN_H + 200

# =========================
# WARNA GAME
# =========================
COLOR_SKY = (135, 190, 230)
COLOR_GRASS = (76, 140, 74)
COLOR_DIRT = (122, 92, 58)
COLOR_PLAYER = (255, 200, 0)

# =========================
# CHECKPOINT P2
# =========================
SAFE_FALL_PX = 400
STUN_FALL_PX = 1200
STUN_SECONDS = 1.0
CHECKPOINT_DEBOUNCE = 0.5
RESPAWN_FADE = 0.5

# =========================
# TANGGA P2
# =========================
LADDER_SPEED = 80
LADDER_SNAP_PX = 4

# =========================
# UI/UX P3
# =========================
LEVEL_HEIGHT_PX = 1000

UI_FONT_SIZE = 24
UI_SMALL_FONT_SIZE = 18
UI_TITLE_FONT_SIZE = 48

UI_RESET_HOLD_SECONDS = 1.0

COLOR_UI_PANEL = (25, 35, 50)
COLOR_UI_TEXT = (255, 255, 255)
COLOR_UI_BUTTON = (55, 105, 145)
COLOR_UI_BUTTON_HOVER = (80, 145, 190)
COLOR_UI_ACCENT = (255, 220, 90)
