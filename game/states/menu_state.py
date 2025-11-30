"""
Menu state - Title screen
"""
import pygame
import math
from game.states.base_state import BaseState
from game.systems.renderer import get_renderer
from config import Colors, WindowConfig


class MenuState(BaseState):
    """Title/menu screen state"""

    def __init__(self, game_manager):
        """Initialize menu state"""
        super().__init__(game_manager)
        self.renderer = get_renderer()
        self.blink_timer = 0

    def enter(self):
        """Enter menu state"""
        self.blink_timer = 0

    def exit(self):
        """Exit menu state"""
        pass

    def handle_event(self, event):
        """Handle events"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # Start game
                from game.states.playing_state import PlayingState
                self.game_manager.change_state(PlayingState(self.game_manager))

    def update(self, dt):
        """Update menu"""
        self.blink_timer += dt

    def draw(self, surface):
        """Draw menu"""
        # Clear screen
        surface.fill(Colors.DARK_BG)

        # Draw title
        self.renderer.draw_neon_text(
            surface,
            "NEON BIPLANE",
            (WindowConfig.WIDTH // 2, WindowConfig.HEIGHT // 3),
            self.renderer.title_font,
            Colors.NEON_PURPLE
        )

        self.renderer.draw_neon_text(
            surface,
            "ASTEROID RUN",
            (WindowConfig.WIDTH // 2, WindowConfig.HEIGHT // 3 + 80),
            self.renderer.large_font,
            Colors.CYAN
        )

        # Draw controls
        y_start = WindowConfig.HEIGHT // 2 + 50
        controls = [
            "ARROWS: Move & Thrust",
            "SPACE: Shoot",
            "P: Pause",
            "ESC: Quit"
        ]

        for i, control in enumerate(controls):
            self.renderer.draw_neon_text(
                surface,
                control,
                (WindowConfig.WIDTH // 2, y_start + i * 35),
                self.renderer.small_font,
                Colors.WHITE,
                glow=False
            )

        # Blinking "Press SPACE to Start" text
        if int(self.blink_timer * 2) % 2 == 0:
            self.renderer.draw_neon_text(
                surface,
                "Press SPACE to Start",
                (WindowConfig.WIDTH // 2, WindowConfig.HEIGHT - 100),
                self.renderer.medium_font,
                Colors.NEON_PINK
            )
