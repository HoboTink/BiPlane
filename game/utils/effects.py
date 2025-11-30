"""
Visual effects - particles, explosions, trails
"""
import pygame
import random
import math
from config import Colors


class Particle:
    """Single particle for effects"""

    def __init__(self, position, velocity, lifetime, color, size=2):
        """
        Initialize particle

        Args:
            position: pygame.math.Vector2
            velocity: pygame.math.Vector2
            lifetime: float, seconds
            color: RGB tuple
            size: int
        """
        self.position = pygame.math.Vector2(position)
        self.velocity = pygame.math.Vector2(velocity)
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.color = color
        self.size = size

    def update(self, dt):
        """
        Update particle

        Args:
            dt: float, delta time in seconds
        """
        self.lifetime -= dt
        self.position += self.velocity * dt

        # Apply drag
        self.velocity *= 0.98

    def is_alive(self):
        """Check if particle is still alive"""
        return self.lifetime > 0

    def draw(self, surface):
        """
        Draw particle

        Args:
            surface: pygame.Surface
        """
        # Fade out over lifetime
        alpha_factor = self.lifetime / self.max_lifetime
        fade_color = tuple(int(c * alpha_factor) for c in self.color)

        pygame.draw.circle(
            surface,
            fade_color,
            (int(self.position.x), int(self.position.y)),
            max(1, int(self.size * alpha_factor))
        )


class ParticleSystem:
    """Manages multiple particle effects"""

    def __init__(self):
        """Initialize particle system"""
        self.particles = []

    def create_explosion(self, position, color, num_particles=20, speed_range=(50, 150)):
        """
        Create an explosion effect

        Args:
            position: pygame.math.Vector2
            color: RGB tuple
            num_particles: int
            speed_range: tuple (min_speed, max_speed)
        """
        for _ in range(num_particles):
            # Random direction
            angle = random.uniform(0, 360)
            speed = random.uniform(*speed_range)

            velocity = pygame.math.Vector2(speed, 0)
            velocity.rotate_ip(angle)

            lifetime = random.uniform(0.3, 0.8)
            size = random.randint(2, 4)

            particle = Particle(position, velocity, lifetime, color, size)
            self.particles.append(particle)

    def create_thrust_particle(self, position, direction, color=Colors.CYAN):
        """
        Create a thrust trail particle

        Args:
            position: pygame.math.Vector2
            direction: pygame.math.Vector2, opposite of thrust direction
            color: RGB tuple
        """
        # Add some randomness to direction
        angle_variation = random.uniform(-15, 15)
        particle_vel = direction.rotate(angle_variation) * random.uniform(20, 40)

        lifetime = random.uniform(0.2, 0.5)
        size = random.randint(2, 3)

        particle = Particle(position, particle_vel, lifetime, color, size)
        self.particles.append(particle)

    def update(self, dt):
        """
        Update all particles

        Args:
            dt: float, delta time in seconds
        """
        # Update and remove dead particles
        for particle in self.particles[:]:
            particle.update(dt)
            if not particle.is_alive():
                self.particles.remove(particle)

    def draw(self, surface):
        """
        Draw all particles

        Args:
            surface: pygame.Surface
        """
        for particle in self.particles:
            particle.draw(surface)

    def clear(self):
        """Clear all particles"""
        self.particles.clear()
