"""
Pattern Generator - Creates varied spawn patterns for debris
"""
import pygame
import random
from config import WindowConfig, WaveConfig


class SpawnPattern:
    """Base class for spawn patterns"""

    def generate_spawn_positions(self, count):
        """
        Generate spawn positions and directions

        Args:
            count: int, number of positions to generate

        Returns:
            List of tuples: [(position, direction), ...]
            where position and direction are pygame.math.Vector2
        """
        raise NotImplementedError


class EdgePattern(SpawnPattern):
    """Standard pattern: spawn randomly around all edges"""

    def generate_spawn_positions(self, count):
        """Generate positions from random edges"""
        positions = []

        for _ in range(count):
            # Choose random edge: 0=top, 1=right, 2=bottom, 3=left
            edge = random.randint(0, 3)

            if edge == 0:  # Top
                x = random.uniform(0, WindowConfig.WIDTH)
                y = -50
            elif edge == 1:  # Right
                x = WindowConfig.WIDTH + 50
                y = random.uniform(0, WindowConfig.HEIGHT)
            elif edge == 2:  # Bottom
                x = random.uniform(0, WindowConfig.WIDTH)
                y = WindowConfig.HEIGHT + 50
            else:  # Left
                x = -50
                y = random.uniform(0, WindowConfig.HEIGHT)

            position = pygame.math.Vector2(x, y)

            # Create direction pointing generally inward
            center = pygame.math.Vector2(WindowConfig.WIDTH / 2, WindowConfig.HEIGHT / 2)
            direction = (center - position).normalize()

            # Add randomness to direction
            angle_variation = random.uniform(-45, 45)
            direction.rotate_ip(angle_variation)

            positions.append((position, direction))

        return positions


class BeltPattern(SpawnPattern):
    """Asteroid belt: all debris spawn from one edge"""

    def generate_spawn_positions(self, count):
        """Generate positions from a single edge"""
        positions = []

        # Choose one edge for entire wave
        edge = random.randint(0, 3)

        for _ in range(count):
            if edge == 0:  # Top
                x = random.uniform(0, WindowConfig.WIDTH)
                y = -50
            elif edge == 1:  # Right
                x = WindowConfig.WIDTH + 50
                y = random.uniform(0, WindowConfig.HEIGHT)
            elif edge == 2:  # Bottom
                x = random.uniform(0, WindowConfig.WIDTH)
                y = WindowConfig.HEIGHT + 50
            else:  # Left
                x = -50
                y = random.uniform(0, WindowConfig.HEIGHT)

            position = pygame.math.Vector2(x, y)

            # Point toward opposite edge with some spread
            if edge == 0:  # From top
                target = pygame.math.Vector2(
                    random.uniform(0, WindowConfig.WIDTH),
                    WindowConfig.HEIGHT + 50
                )
            elif edge == 1:  # From right
                target = pygame.math.Vector2(
                    -50,
                    random.uniform(0, WindowConfig.HEIGHT)
                )
            elif edge == 2:  # From bottom
                target = pygame.math.Vector2(
                    random.uniform(0, WindowConfig.WIDTH),
                    -50
                )
            else:  # From left
                target = pygame.math.Vector2(
                    WindowConfig.WIDTH + 50,
                    random.uniform(0, WindowConfig.HEIGHT)
                )

            direction = (target - position).normalize()

            positions.append((position, direction))

        return positions


class CrossfirePattern(SpawnPattern):
    """Crossfire: debris spawn in opposite pairs"""

    def generate_spawn_positions(self, count):
        """Generate positions in opposite pairs"""
        positions = []

        # Create pairs from opposite edges
        pairs_needed = (count + 1) // 2  # Round up

        for i in range(pairs_needed):
            # Choose axis: 0=horizontal (left/right), 1=vertical (top/bottom)
            axis = random.randint(0, 1)

            if axis == 0:  # Horizontal
                # Left side
                y1 = random.uniform(0, WindowConfig.HEIGHT)
                pos1 = pygame.math.Vector2(-50, y1)
                dir1 = pygame.math.Vector2(1, 0)
                dir1.rotate_ip(random.uniform(-30, 30))

                # Right side
                y2 = random.uniform(0, WindowConfig.HEIGHT)
                pos2 = pygame.math.Vector2(WindowConfig.WIDTH + 50, y2)
                dir2 = pygame.math.Vector2(-1, 0)
                dir2.rotate_ip(random.uniform(-30, 30))

            else:  # Vertical
                # Top
                x1 = random.uniform(0, WindowConfig.WIDTH)
                pos1 = pygame.math.Vector2(x1, -50)
                dir1 = pygame.math.Vector2(0, 1)
                dir1.rotate_ip(random.uniform(-30, 30))

                # Bottom
                x2 = random.uniform(0, WindowConfig.WIDTH)
                pos2 = pygame.math.Vector2(x2, WindowConfig.HEIGHT + 50)
                dir2 = pygame.math.Vector2(0, -1)
                dir2.rotate_ip(random.uniform(-30, 30))

            positions.append((pos1, dir1))
            if len(positions) < count:  # Don't exceed requested count
                positions.append((pos2, dir2))

        return positions[:count]  # Trim to exact count


class PatternGenerator:
    """Manages spawn pattern selection"""

    def __init__(self):
        """Initialize pattern generator"""
        self.patterns = {
            'edge': EdgePattern(),
            'belt': BeltPattern(),
            'crossfire': CrossfirePattern()
        }

    def get_pattern(self, wave_number):
        """
        Get spawn pattern for a wave

        Args:
            wave_number: int

        Returns:
            SpawnPattern
        """
        # Special wave patterns
        if wave_number in WaveConfig.BELT_WAVES:
            return self.patterns['belt']
        elif wave_number in WaveConfig.CROSSFIRE_WAVES:
            return self.patterns['crossfire']
        else:
            # Default edge pattern
            return self.patterns['edge']
