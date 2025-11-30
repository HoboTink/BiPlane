"""
Base entity class for all game objects
"""
import pygame
from abc import ABC, abstractmethod


class Entity(ABC):
    """Abstract base class for all game entities"""

    def __init__(self, position, velocity=None, rotation=0):
        """
        Initialize entity

        Args:
            position: pygame.math.Vector2
            velocity: pygame.math.Vector2 (optional)
            rotation: float, degrees
        """
        self.position = pygame.math.Vector2(position)
        self.velocity = pygame.math.Vector2(velocity) if velocity else pygame.math.Vector2(0, 0)
        self.rotation = rotation

    @abstractmethod
    def update(self, dt):
        """
        Update entity logic

        Args:
            dt: float, delta time in seconds
        """
        pass

    @abstractmethod
    def draw(self, surface):
        """
        Draw entity to surface

        Args:
            surface: pygame.Surface
        """
        pass

    @abstractmethod
    def get_collision_polygon(self):
        """
        Get collision polygon in world coordinates

        Returns:
            List of pygame.math.Vector2 points
        """
        pass
