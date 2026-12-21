
"""
Asset Loader - Mount Giga 2D
P5 Visual & Audio

Memuat gambar dan audio dengan aman.
Jika file gambar tidak ditemukan, loader akan
menghasilkan kotak pengganti agar game tidak crash.
"""

from pathlib import Path
import pygame


# ==========================================
# 1. LOKASI FOLDER ASET
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

ASSET_DIR = BASE_DIR / "assets"
IMAGE_DIR = ASSET_DIR / "images"
AUDIO_DIR = ASSET_DIR / "audio"


# ==========================================
# 2. STATUS AUDIO
# ==========================================

AUDIO_READY = False


def init_audio():
    """
    Menginisialisasi mixer Pygame.
    Jika mixer gagal, game tetap dapat berjalan.
    """
    global AUDIO_READY

    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init()

        AUDIO_READY = True
        return True

    except pygame.error as error:
        print(f"[ASSET] Audio tidak tersedia: {error}")
        AUDIO_READY = False
        return False


# ==========================================
# 3. GAMBAR PENGGANTI
# ==========================================

def placeholder_image(size=(64, 64)):
    """
    Membuat gambar pengganti jika file PNG hilang.
    """
    width, height = size

    surface = pygame.Surface(
        (width, height),
        pygame.SRCALPHA
    )

    surface.fill((180, 40, 40, 255))

    # Pola kotak-kotak sebagai tanda aset hilang
    tile = 12

    for y in range(0, height, tile):
        for x in range(0, width, tile):

            if (x // tile + y // tile) % 2 == 0:
                pygame.draw.rect(
                    surface,
                    (255, 210, 210),
                    (x, y, tile, tile)
                )

    pygame.draw.rect(
        surface,
        (40, 20, 20),
        surface.get_rect(),
        2
    )

    return surface


# ==========================================
# 4. LOADER GAMBAR
# ==========================================

def load_image(filename, size=None):
    """
    Memuat gambar dari assets/images.

    Parameter:
    filename : nama file PNG
    size     : ukuran gambar (width, height)

    Jika file tidak ditemukan atau gagal dibaca,
    gambar pengganti akan digunakan.
    """

    image_path = IMAGE_DIR / filename

    try:
        if not image_path.is_file():
            raise FileNotFoundError(
                f"Aset gambar tidak ditemukan: {image_path}"
            )

        image = pygame.image.load(str(image_path))

        if pygame.display.get_surface() is not None:
            image = image.convert_alpha()
        else:
            image = image.copy()

        if size is not None:
            image = pygame.transform.scale(image, size)

        return image

    except (pygame.error, OSError, FileNotFoundError) as error:
        print(f"[ASSET] Gagal memuat gambar {filename}: {error}")

        fallback_size = size if size else (64, 64)

        return placeholder_image(fallback_size)


# ==========================================
# 5. LOADER AUDIO
# ==========================================

def load_sound(filename):
    """
    Memuat suara dari assets/audio.

    Mengembalikan None jika audio tidak tersedia.
    Game tetap dapat berjalan tanpa audio.
    """

    if not init_audio():
        return None

    audio_path = AUDIO_DIR / filename

    try:
        if not audio_path.is_file():
            raise FileNotFoundError(
                f"File audio tidak ditemukan: {audio_path}"
            )

        return pygame.mixer.Sound(str(audio_path))

    except (pygame.error, OSError, FileNotFoundError) as error:
        print(f"[ASSET] Gagal memuat audio {filename}: {error}")
        return None


# ==========================================
# 6. MEMUTAR AUDIO
# ==========================================

def play_sound(sound):
    """
    Memutar efek suara jika tersedia.
    """

    if sound is None:
        return

    try:
        sound.play()

    except pygame.error as error:
        print(f"[ASSET] Gagal memutar suara: {error}")


# ==========================================
# 7. DAFTAR ASET VISUAL ZONA 1
# ==========================================

IMAGES = {
    "platform_grass": "Zone1_Platform_Grass_A.png",
    "platform_safe": "Zone1_Platform_Safe.png",
    "platform_slippery": "Zone1_Platform_Slippery.png",
    "platform_brittle": "Zone1_Platform_Brittle.png",

    "ladder": "Zone1_Ladder_Wood.png",

    "lantern_off": "Zone1_Lantern_Off.png",
    "lantern_on": "Zone1_Lantern_On.png",

    "finish_flag": "Zone1_Finish_Flag.png",

    "player": "Zone1_Player.png",
    "sky": "Zone1_Sky.png",
}


def load_all_images():
    """
    Memuat seluruh gambar Zona 1.
    Mengembalikan dictionary berisi Surface Pygame.
    """

    loaded_images = {}

    for key, filename in IMAGES.items():
        loaded_images[key] = load_image(filename)

    return loaded_images


# ==========================================
# 8. DAFTAR EFEK SUARA
# ==========================================

SOUNDS = {
    "jump": "jump.wav",
    "checkpoint": "checkpoint.wav",
    "fall": "fall.wav",
}


def load_all_sounds():
    """
    Memuat seluruh efek suara game.
    Nilai audio yang gagal dimuat akan menjadi None.
    """

    loaded_sounds = {}

    for key, filename in SOUNDS.items():
        loaded_sounds[key] = load_sound(filename)

    return loaded_sounds
