"""
Wave Manager - Handles wave progression and debris spawning
"""
import pygame
import random
from game.entities.debris import Debris, DebrisSize
from game.systems.difficulty_profile import DifficultyProfile
from game.systems.pattern_generator import PatternGenerator
from config import WaveConfig, WindowConfig, DebrisConfig


class WaveManager:
    """Manages wave progression and debris spawning"""

    def __init__(self):
        """Initialize wave manager"""
        self.current_wave = 1
        self.wave_delay = 0
        self.wave_active = False

        # New difficulty systems
        self.difficulty_profile = DifficultyProfile()
        self.pattern_generator = PatternGenerator()

    def spawn_wave(self, wave_number):
        """
        Spawn debris for a wave using multi-dimensional difficulty

        Args:
            wave_number: int

        Returns:
            List of Debris objects
        """
        debris_list = []

        # Get difficulty profile for this wave
        wave_profile = self.difficulty_profile.get_wave_profile(wave_number)

        # Get debris composition (list of sizes)
        debris_sizes = wave_profile.get_debris_composition()

        # Get spawn pattern
        spawn_pattern = self.pattern_generator.get_pattern(wave_number)

        # Generate spawn positions and directions
        spawn_data = spawn_pattern.generate_spawn_positions(len(debris_sizes))

        # Create debris with varied sizes and speed multipliers
        for size, (position, direction) in zip(debris_sizes, spawn_data):
            debris = self._create_debris(size, position, direction, wave_profile.speed_multiplier)
            debris_list.append(debris)

        self.wave_active = True
        return debris_list

    def _create_debris(self, size, position, direction, speed_multiplier):
        """
        Create debris with specified parameters

        Args:
            size: DebrisSize enum
            position: pygame.math.Vector2
            direction: pygame.math.Vector2 (normalized)
            speed_multiplier: float

        Returns:
            Debris
        """
        # Get base speed range for this size
        if size == DebrisSize.LARGE:
            speed_range = DebrisConfig.LARGE_SPEED_RANGE
        elif size == DebrisSize.MEDIUM:
            speed_range = DebrisConfig.MEDIUM_SPEED_RANGE
        else:  # SMALL
            speed_range = DebrisConfig.SMALL_SPEED_RANGE

        # Apply speed multiplier to base speed
        base_speed = random.uniform(*speed_range)
        speed = base_speed * speed_multiplier

        # Create velocity
        velocity = direction * speed

        return Debris(position, size, velocity)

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
