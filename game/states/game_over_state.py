"""
Game Over state
"""
import pygame
from game.states.base_state import BaseState
from game.systems.renderer import get_renderer
from config import Colors, WindowConfig


class GameOverState(BaseState):
    """Game over screen state"""

    def __init__(self, game_manager, final_score=0):
        """
        Initialize game over state

        Args:
            game_manager: GameManager
            final_score: int, final score achieved
        """
        super().__init__(game_manager)
        self.renderer = get_renderer()
        self.final_score = final_score
        self.blink_timer = 0

    def enter(self):
        """Enter game over state"""
        self.blink_timer = 0

    def exit(self):
        """Exit game over state"""
        pass

    def handle_event(self, event):
        """Handle events"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # Return to menu
                from game.states.menu_state import MenuState
                self.game_manager.change_state(MenuState(self.game_manager))

    def update(self, dt):
        """Update game over screen"""
        self.blink_timer += dt

    def draw(self, surface):
        """Draw game over screen"""
        # Clear screen
        surface.fill(Colors.DARK_BG)

        # Draw "GAME OVER" title
        self.renderer.draw_neon_text(
            surface,
            "GAME OVER",
            (WindowConfig.WIDTH // 2, WindowConfig.HEIGHT // 3),
            self.renderer.title_font,
            Colors.NEON_PINK
        )

        # Draw final score
        self.renderer.draw_neon_text(
            surface,
            f"FINAL SCORE: {self.final_score:06d}",
            (WindowConfig.WIDTH // 2, WindowConfig.HEIGHT // 2),
            self.renderer.large_font,
            Colors.CYAN
        )

        # Blinking restart text
        if int(self.blink_timer * 2) % 2 == 0:
            self.renderer.draw_neon_text(
                surface,
                "Press SPACE to Return to Menu",
                (WindowConfig.WIDTH // 2, WindowConfig.HEIGHT - 100),
                self.renderer.medium_font,
                Colors.NEON_PURPLE
            )
