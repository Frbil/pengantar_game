
import pygame
import config


class UI:
    def __init__(self):
        self.font = pygame.font.SysFont(
            "arial", config.UI_FONT_SIZE, bold=True
        )
        self.small_font = pygame.font.SysFont(
            "arial", config.UI_SMALL_FONT_SIZE
        )
        self.title_font = pygame.font.SysFont(
            "arial", config.UI_TITLE_FONT_SIZE, bold=True
        )

        # Tombol reset diperlebar agar teks terlihat utuh.
        self.reset_button = pygame.Rect(
            config.SCREEN_W - 270, 18, 250, 48
        )

        self.reset_hold_start = None
        self.buttons = {}

    def draw_text(self, screen, text, font, color, center):
        image = font.render(text, True, color)
        rect = image.get_rect(center=center)
        screen.blit(image, rect)

    def draw_button(self, screen, text, rect, mouse_pos):
        color = (
            config.COLOR_UI_BUTTON_HOVER
            if rect.collidepoint(mouse_pos)
            else config.COLOR_UI_BUTTON
        )

        pygame.draw.rect(screen, color, rect, border_radius=10)
        pygame.draw.rect(
            screen,
            config.COLOR_UI_TEXT,
            rect,
            2,
            border_radius=10
        )

        self.draw_text(
            screen, text, self.font,
            config.COLOR_UI_TEXT, rect.center
        )

    def make_button(self, name, text, center_y):
        rect = pygame.Rect(0, 0, 260, 55)
        rect.center = (config.SCREEN_W // 2, center_y)
        self.buttons[name] = rect
        return rect

    def handle_menu_click(self, event, state):
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            return None

        if state == "MENU":
            if self.buttons.get("start") and self.buttons["start"].collidepoint(event.pos):
                return "PLAYING"

            if self.buttons.get("quit") and self.buttons["quit"].collidepoint(event.pos):
                return "QUIT"

        elif state == "PAUSED":
            if self.buttons.get("resume") and self.buttons["resume"].collidepoint(event.pos):
                return "PLAYING"

            if self.buttons.get("restart") and self.buttons["restart"].collidepoint(event.pos):
                return "RESTART"

            if self.buttons.get("menu") and self.buttons["menu"].collidepoint(event.pos):
                return "MENU"

        elif state == "RESULT":
            if self.buttons.get("restart") and self.buttons["restart"].collidepoint(event.pos):
                return "RESTART"

            if self.buttons.get("menu") and self.buttons["menu"].collidepoint(event.pos):
                return "MENU"

        return None

    def draw_menu(self, screen):
        screen.fill((35, 65, 95))

        self.draw_text(
            screen, "MOUNT GIGA", self.title_font,
            config.COLOR_UI_TEXT,
            (config.SCREEN_W // 2, 125)
        )

        self.draw_text(
            screen, "2D Mountain Adventure", self.small_font,
            config.COLOR_UI_ACCENT,
            (config.SCREEN_W // 2, 175)
        )

        mouse = pygame.mouse.get_pos()

        start = self.make_button("start", "MAIN / MULAI", 270)
        quit_button = self.make_button("quit", "KELUAR", 345)

        self.draw_button(screen, "MAIN / MULAI", start, mouse)
        self.draw_button(screen, "KELUAR", quit_button, mouse)

        self.draw_text(
            screen, "A / D atau Panah : Bergerak",
            self.small_font, config.COLOR_UI_TEXT,
            (config.SCREEN_W // 2, 425)
        )

        self.draw_text(
            screen, "SPACE : Lompat | W / S : Panjat",
            self.small_font, config.COLOR_UI_TEXT,
            (config.SCREEN_W // 2, 455)
        )

        self.draw_text(
            screen, "ESC : Jeda",
            self.small_font, config.COLOR_UI_TEXT,
            (config.SCREEN_W // 2, 485)
        )

    def draw_hud(self, screen, altitude, checkpoint, total, zone, elapsed):
        altitude_text = f"{max(0, int(altitude)):,}".replace(",", ".")
        altitude_text += " m"

        self.draw_text(
            screen, altitude_text, self.font,
            config.COLOR_UI_TEXT,
            (config.SCREEN_W // 2, 28)
        )

        self.draw_text(
            screen, f"CP {checkpoint}/{total} - {zone}",
            self.small_font, config.COLOR_UI_TEXT,
            (config.SCREEN_W // 2, 62)
        )

        self.draw_text(
            screen, f"Waktu: {elapsed:.1f} detik",
            self.small_font, config.COLOR_UI_TEXT,
            (100, 25)
        )

        mouse = pygame.mouse.get_pos()

        self.draw_button(
            screen, "TAHAN RESET 1 DETIK",
            self.reset_button, mouse
        )

        if self.reset_hold_start is not None:
            progress = min(
                1.0,
                (pygame.time.get_ticks() / 1000
                 - self.reset_hold_start)
                / config.UI_RESET_HOLD_SECONDS
            )

            bar = pygame.Rect(
                self.reset_button.x,
                self.reset_button.bottom + 5,
                int(self.reset_button.width * progress),
                7
            )

            pygame.draw.rect(
                screen, config.COLOR_UI_ACCENT, bar
            )

    def handle_reset_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.reset_button.collidepoint(event.pos):
                self.reset_hold_start = pygame.time.get_ticks() / 1000

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.reset_hold_start = None

    def reset_completed(self):
        if self.reset_hold_start is None:
            return False

        held = (
            pygame.time.get_ticks() / 1000
            - self.reset_hold_start
        )

        if held >= config.UI_RESET_HOLD_SECONDS:
            self.reset_hold_start = None
            return True

        return False

    def draw_overlay(self, screen, title, buttons):
        shade = pygame.Surface(
            (config.SCREEN_W, config.SCREEN_H),
            pygame.SRCALPHA
        )

        shade.fill((0, 0, 0, 185))
        screen.blit(shade, (0, 0))

        self.draw_text(
            screen, title, self.title_font,
            config.COLOR_UI_ACCENT,
            (config.SCREEN_W // 2, 145)
        )

        mouse = pygame.mouse.get_pos()

        for name, text, center_y in buttons:
            rect = self.make_button(name, text, center_y)
            self.draw_button(screen, text, rect, mouse)

    def draw_pause(self, screen):
        self.draw_overlay(screen, "GAME DIJEDA", [
            ("resume", "LANJUT", 250),
            ("restart", "ULANG", 325),
            ("menu", "KEMBALI KE MENU", 400)
        ])

    def draw_result(self, screen, elapsed):
        self.draw_overlay(screen, "KAMU MENANG!", [
            ("restart", "MAIN ULANG", 325),
            ("menu", "KEMBALI KE MENU", 400)
        ])

        self.draw_text(
            screen, f"Waktu tempuh: {elapsed:.2f} detik",
            self.small_font, config.COLOR_UI_TEXT,
            (config.SCREEN_W // 2, 235)
        )
