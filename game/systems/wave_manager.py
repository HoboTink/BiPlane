"""
Wave Manager - Handles wave progression and debris spawning
"""
import pygame
import random
from game.entities.debris import Debris, DebrisSize
from config import WaveConfig, WindowConfig, DebrisConfig


class WaveManager:
    """Manages wave progression and debris spawning"""

    def __init__(self):
        """Initialize wave manager"""
        self.current_wave = 1
        self.wave_delay = 0
        self.wave_active = False

    def spawn_wave(self, wave_number):
        """
        Spawn debris for a wave

        Args:
            wave_number: int

        Returns:
            List of Debris objects
        """
        debris_list = []

        # Calculate number of debris for this wave
        num_debris = WaveConfig.STARTING_DEBRIS + (wave_number - 1) * WaveConfig.DEBRIS_PER_WAVE

        # Cap at reasonable number
        num_debris = min(num_debris, 30)

        # Spawn debris at screen edges
        for _ in range(num_debris):
            debris = self._create_edge_debris()
            debris_list.append(debris)

        self.wave_active = True
        return debris_list

    def _create_edge_debris(self):
        """
        Create debris at a random screen edge

        Returns:
            Debris
        """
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

        # Create with random velocity pointing generally inward
        center = pygame.math.Vector2(WindowConfig.WIDTH / 2, WindowConfig.HEIGHT / 2)
        direction = (center - position).normalize()

        # Add some randomness to direction
        angle_variation = random.uniform(-45, 45)
        direction.rotate_ip(angle_variation)

        speed = random.uniform(*DebrisConfig.LARGE_SPEED_RANGE)
        velocity = direction * speed

        return Debris(position, DebrisSize.LARGE, velocity)

    def update(self, dt, debris_list):
        """
        Update wave state

        Args:
            dt: float, delta time in seconds
            debris_list: List of active Debris objects

        Returns:
            List of new Debris to spawn (empty if no new wave)
        """
        # Check if wave is complete
        if self.wave_active and len(debris_list) == 0:
            self.wave_active = False
            self.wave_delay = WaveConfig.WAVE_DELAY

        # Count down wave delay
        if not self.wave_active and self.wave_delay > 0:
            self.wave_delay -= dt

            # Start next wave
            if self.wave_delay <= 0:
                self.current_wave += 1
                return self.spawn_wave(self.current_wave)

        return []

    def start_game(self):
        """
        Start a new game from wave 1

        Returns:
            List of initial Debris objects
        """
        self.current_wave = 1
        self.wave_delay = 0
        return self.spawn_wave(1)
