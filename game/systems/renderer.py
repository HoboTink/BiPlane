"""
Rendering utilities for UI and effects
"""
import pygame
from config import Colors


class Renderer:
    """Handles UI rendering and text effects"""

    def __init__(self):
        """Initialize renderer"""
        # Load fonts
        self.title_font = pygame.font.Font(None, 72)
        self.large_font = pygame.font.Font(None, 48)
        self.medium_font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)

    def draw_neon_text(self, surface, text, pos, font, color, glow=True):
        """
        Draw text with neon glow effect

        Args:
            surface: pygame.Surface
            text: str
            pos: tuple (x, y), center position
            font: pygame.font.Font
            color: RGB tuple
            glow: bool, whether to add glow effect
        """
        if glow:
            # Draw dark shadow
            shadow_surf = font.render(text, True, Colors.BLACK)
            shadow_rect = shadow_surf.get_rect(center=(pos[0] + 3, pos[1] + 3))
            surface.blit(shadow_surf, shadow_rect)

            # Draw colored outline (8 directions for glow)
            for offset_x in [-2, 0, 2]:
                for offset_y in [-2, 0, 2]:
                    if offset_x == 0 and offset_y == 0:
                        continue
                    outline_surf = font.render(text, True, color)
                    outline_rect = outline_surf.get_rect(
                        center=(pos[0] + offset_x, pos[1] + offset_y)
                    )
                    surface.blit(outline_surf, outline_rect)

        # Draw bright center
        bright_color = tuple(min(255, c + 50) for c in color)
        text_surf = font.render(text, True, bright_color)
        text_rect = text_surf.get_rect(center=pos)
        surface.blit(text_surf, text_rect)

    def draw_hud(self, surface, lives, score, wave):
        """
        Draw HUD elements

        Args:
            surface: pygame.Surface
            lives: int
            score: int
            wave: int
        """
        # Draw lives (top left)
        lives_text = f"LIVES: {lives}"
        self.draw_neon_text(
            surface,
            lives_text,
            (100, 30),
            self.small_font,
            Colors.WHITE,
            glow=False
        )

        # Draw score (top center)
        score_text = f"SCORE: {score:06d}"
        from config import WindowConfig
        self.draw_neon_text(
            surface,
            score_text,
            (WindowConfig.WIDTH // 2, 30),
            self.small_font,
            Colors.CYAN,
            glow=False
        )

        # Draw wave (top right)
        wave_text = f"WAVE: {wave}"
        self.draw_neon_text(
            surface,
            wave_text,
            (WindowConfig.WIDTH - 100, 30),
            self.small_font,
            Colors.NEON_PURPLE,
            glow=False
        )


# Global renderer instance
_renderer = None


def get_renderer():
    """Get or create global renderer instance"""
    global _renderer
    if _renderer is None:
        _renderer = Renderer()
    return _renderer
