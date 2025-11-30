"""
Bullet entity fired by the player
"""
import pygame
from game.entities.entity import Entity
from game.utils.vector_math import screen_wrap
from game.utils.geometry import draw_neon_line
from config import BulletConfig


class Bullet(Entity):
    """Player bullet projectile"""

    def __init__(self, position, direction, rotation):
        """
        Initialize bullet

        Args:
            position: pygame.math.Vector2, spawn position
            direction: pygame.math.Vector2, normalized direction vector
            rotation: float, angle in degrees (for visual)
        """
        # Calculate velocity
        velocity = direction.normalize() * BulletConfig.SPEED

        super().__init__(position, velocity, rotation)

        self.lifetime = BulletConfig.LIFETIME

    def update(self, dt):
        """
        Update bullet

        Args:
            dt: float, delta time in seconds
        """
        # Decrease lifetime
        self.lifetime -= dt

        # Update position
        self.position += self.velocity

        # Screen wrapping
        self.position = screen_wrap(self.position)

    def is_expired(self):
        """
        Check if bullet should be removed

        Returns:
            bool
        """
        return self.lifetime <= 0

    def draw(self, surface):
        """
        Draw bullet as a small neon line

        Args:
            surface: pygame.Surface
        """
        # Draw as a small line in direction of travel
        back_offset = self.velocity.normalize() * -BulletConfig.SIZE
        front = (self.position.x, self.position.y)
        back = (self.position.x + back_offset.x, self.position.y + back_offset.y)

        draw_neon_line(surface, back, front, BulletConfig.COLOR, width=2)

    def get_collision_polygon(self):
        """
        Get collision polygon (simplified as small rectangle)

        Returns:
            List of pygame.math.Vector2
        """
        # Create a small rectangle around the bullet
        half_size = BulletConfig.SIZE / 2
        perpendicular = pygame.math.Vector2(-self.velocity.y, self.velocity.x).normalize() * half_size
        forward = self.velocity.normalize() * half_size

        return [
            self.position + forward + perpendicular,
            self.position + forward - perpendicular,
            self.position - forward - perpendicular,
            self.position - forward + perpendicular,
        ]
