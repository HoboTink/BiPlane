"""
Starfield background effect
"""
import pygame
import random
from config import WindowConfig, Colors


class Star:
    """Single star in the starfield"""

    def __init__(self):
        """Initialize star with random position and properties"""
        self.x = random.uniform(0, WindowConfig.WIDTH)
        self.y = random.uniform(0, WindowConfig.HEIGHT)
        self.speed = random.uniform(0.1, 0.5)
        self.brightness = random.randint(50, 200)
        self.size = random.choice([1, 1, 1, 2])  # Mostly size 1

    def update(self, dt):
        """
        Update star position

        Args:
            dt: float, delta time in seconds
        """
        # Drift slowly
        self.y += self.speed * 10 * dt

        # Wrap around
        if self.y > WindowConfig.HEIGHT:
            self.y = 0
            self.x = random.uniform(0, WindowConfig.WIDTH)

    def draw(self, surface):
        """
        Draw star

        Args:
            surface: pygame.Surface
        """
        color = (self.brightness, self.brightness, self.brightness)
        pygame.draw.circle(surface, color, (int(self.x), int(self.y)), self.size)


class Starfield:
    """Animated starfield background"""

    def __init__(self, num_stars=100):
        """
        Initialize starfield

        Args:
            num_stars: int, number of stars
        """
        self.stars = [Star() for _ in range(num_stars)]

    def update(self, dt):
        """
        Update all stars

        Args:
            dt: float, delta time in seconds
        """
        for star in self.stars:
            star.update(dt)

    def draw(self, surface):
        """
        Draw all stars

        Args:
            surface: pygame.Surface
        """
        for star in self.stars:
            star.draw(surface)
