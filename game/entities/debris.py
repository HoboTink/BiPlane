"""
Debris/Asteroid entities
"""
import pygame
import random
from enum import Enum
from game.entities.entity import Entity
from game.utils.vector_math import screen_wrap
from game.utils.geometry import transform_polygon, draw_neon_polygon
from config import DebrisConfig, Colors


class DebrisSize(Enum):
    """Debris size categories"""
    LARGE = 1
    MEDIUM = 2
    SMALL = 3


class Debris(Entity):
    """Asteroid debris with randomized shape"""

    def __init__(self, position, size=DebrisSize.LARGE, velocity=None):
        """
        Initialize debris

        Args:
            position: pygame.math.Vector2
            size: DebrisSize enum
            velocity: pygame.math.Vector2 (optional, will be randomized if None)
        """
        # Generate random velocity if not provided
        if velocity is None:
            velocity = self._generate_random_velocity(size)

        super().__init__(position, velocity, 0)

        self.size = size
        self.rotation_speed = random.uniform(*DebrisConfig.ROTATION_SPEED_RANGE)

        # Generate randomized shape
        self.vertices = self._generate_shape()

    def _generate_random_velocity(self, size):
        """
        Generate random velocity based on size

        Args:
            size: DebrisSize

        Returns:
            pygame.math.Vector2
        """
        # Get speed range based on size
        if size == DebrisSize.LARGE:
            speed_range = DebrisConfig.LARGE_SPEED_RANGE
        elif size == DebrisSize.MEDIUM:
            speed_range = DebrisConfig.MEDIUM_SPEED_RANGE
        else:  # SMALL
            speed_range = DebrisConfig.SMALL_SPEED_RANGE

        # Random angle and speed
        angle = random.uniform(0, 360)
        speed = random.uniform(*speed_range)

        velocity = pygame.math.Vector2(speed, 0)
        velocity.rotate_ip(angle)

        return velocity

    def _generate_shape(self):
        """
        Generate randomized polygon shape

        Returns:
            List of pygame.math.Vector2
        """
        # Get base size
        if self.size == DebrisSize.LARGE:
            base_radius = DebrisConfig.LARGE_SIZE
        elif self.size == DebrisSize.MEDIUM:
            base_radius = DebrisConfig.MEDIUM_SIZE
        else:  # SMALL
            base_radius = DebrisConfig.SMALL_SIZE

        # Generate 6-10 vertices for irregular asteroid shape
        num_vertices = random.randint(6, 10)
        vertices = []

        for i in range(num_vertices):
            # Evenly space angles with some randomness
            base_angle = (360 / num_vertices) * i
            angle = base_angle + random.uniform(-15, 15)

            # Randomize radius for irregular shape
            radius = base_radius + random.uniform(-base_radius * 0.3, base_radius * 0.3)

            # Create vertex
            vertex = pygame.math.Vector2(radius, 0)
            vertex.rotate_ip(angle)
            vertices.append(vertex)

        return vertices

    def get_size_radius(self):
        """
        Get the effective radius of this debris size

        Returns:
            float
        """
        if self.size == DebrisSize.LARGE:
            return DebrisConfig.LARGE_SIZE
        elif self.size == DebrisSize.MEDIUM:
            return DebrisConfig.MEDIUM_SIZE
        else:
            return DebrisConfig.SMALL_SIZE

    def get_points(self):
        """
        Get point value for destroying this debris

        Returns:
            int
        """
        if self.size == DebrisSize.LARGE:
            return DebrisConfig.LARGE_POINTS
        elif self.size == DebrisSize.MEDIUM:
            return DebrisConfig.MEDIUM_POINTS
        else:
            return DebrisConfig.SMALL_POINTS

    def split(self):
        """
        Split debris into smaller pieces

        Returns:
            List of Debris objects (or empty list if SMALL)
        """
        if self.size == DebrisSize.SMALL:
            return []

        # Determine new size
        new_size = DebrisSize.MEDIUM if self.size == DebrisSize.LARGE else DebrisSize.SMALL

        # Create 2 smaller debris pieces
        pieces = []
        for i in range(DebrisConfig.SPLIT_COUNT):
            # Offset position slightly
            angle = (360 / DebrisConfig.SPLIT_COUNT) * i + random.uniform(-30, 30)
            offset = pygame.math.Vector2(10, 0)
            offset.rotate_ip(angle)
            new_pos = self.position + offset

            # Create new velocity (inherit some of parent's velocity + random)
            inherited_velocity = self.velocity * 0.5
            random_velocity = pygame.math.Vector2(random.uniform(-2, 2), random.uniform(-2, 2))
            new_velocity = inherited_velocity + random_velocity

            pieces.append(Debris(new_pos, new_size, new_velocity))

        return pieces

    def update(self, dt):
        """
        Update debris

        Args:
            dt: float, delta time in seconds
        """
        # Update rotation
        self.rotation += self.rotation_speed

        # Update position
        self.position += self.velocity

        # Screen wrapping
        self.position = screen_wrap(self.position)

    def draw(self, surface):
        """
        Draw debris with neon purple outline

        Args:
            surface: pygame.Surface
        """
        # Transform vertices to world coordinates
        points = transform_polygon(self.vertices, self.position, self.rotation)

        # Draw neon purple debris
        draw_neon_polygon(surface, points, Colors.NEON_PURPLE, width=2)

    def get_collision_polygon(self):
        """
        Get collision polygon in world coordinates

        Returns:
            List of pygame.math.Vector2
        """
        collision_points = []
        for vertex in self.vertices:
            rotated = vertex.rotate(self.rotation)
            world_pos = self.position + rotated
            collision_points.append(world_pos)

        return collision_points
