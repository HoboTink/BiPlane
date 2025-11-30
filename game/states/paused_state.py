"""
Paused state - Overlay on playing state
"""
import pygame
from game.states.base_state import BaseState
from game.systems.renderer import get_renderer
from config import Colors, WindowConfig


class PausedState(BaseState):
    """Pause overlay state"""

    def __init__(self, game_manager):
        """Initialize paused state"""
        super().__init__(game_manager)
        self.renderer = get_renderer()

    def enter(self):
        """Enter paused state"""
        pass

    def exit(self):
        """Exit paused state"""
        pass

    def handle_event(self, event):
        """Handle events"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                # Unpause
                self.game_manager.pop_state()

    def update(self, dt):
        """Update paused state (nothing to update)"""
        pass

    def draw(self, surface):
        """Draw pause overlay"""
        # Draw semi-transparent overlay
        overlay = pygame.Surface((WindowConfig.WIDTH, WindowConfig.HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(Colors.BLACK)
        surface.blit(overlay, (0, 0))

        # Draw "PAUSED" text
        self.renderer.draw_neon_text(
            surface,
            "PAUSED",
            (WindowConfig.WIDTH // 2, WindowConfig.HEIGHT // 2 - 50),
            self.renderer.title_font,
            Colors.CYAN
        )

        # Draw resume instruction
        self.renderer.draw_neon_text(
            surface,
            "Press P to Resume",
            (WindowConfig.WIDTH // 2, WindowConfig.HEIGHT // 2 + 50),
            self.renderer.medium_font,
            Colors.WHITE
        )
