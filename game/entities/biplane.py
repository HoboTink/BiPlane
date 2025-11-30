"""
Player biplane entity
"""
import pygame
from game.entities.entity import Entity
from game.utils.vector_math import screen_wrap, clamp_magnitude
from game.utils.geometry import transform_polygon, draw_neon_polygon
from config import PlayerConfig, Colors, WindowConfig


class Biplane(Entity):
    """Player-controlled biplane with thrust-based physics"""

    def __init__(self, position=None):
        """Initialize the biplane"""
        if position is None:
            position = pygame.math.Vector2(WindowConfig.WIDTH / 2, WindowConfig.HEIGHT / 2)

        super().__init__(position, pygame.math.Vector2(0, 0), 0)

        # Movement state
        self.thrusting = False
        self.shoot_cooldown = 0

        # Lives and invulnerability
        self.lives = PlayerConfig.STARTING_LIVES
        self.invulnerable_timer = 0

        # Define biplane shape (10-15 points for moderate detail)
        # Oriented pointing up (negative Y)
        self._create_biplane_shape()

    def _create_biplane_shape(self):
        """Create a 1930s-style biplane outline with moderate detail"""
        # Scale factor
        s = PlayerConfig.SIZE / 30

        # Define vertices for a side-view biplane
        self.vertices = [
            # Nose/propeller area
            pygame.math.Vector2(0, -15 * s),  # Nose tip

            # Upper fuselage
            pygame.math.Vector2(3 * s, -12 * s),
            pygame.math.Vector2(4 * s, -8 * s),

            # Upper wing (right side)
            pygame.math.Vector2(12 * s, -6 * s),
            pygame.math.Vector2(12 * s, -4 * s),
            pygame.math.Vector2(4 * s, -4 * s),

            # Back fuselage (right)
            pygame.math.Vector2(4 * s, 0),

            # Tail section
            pygame.math.Vector2(8 * s, 8 * s),   # Tail tip
            pygame.math.Vector2(4 * s, 6 * s),

            # Lower fuselage (right)
            pygame.math.Vector2(4 * s, 4 * s),

            # Lower wing (right side)
            pygame.math.Vector2(12 * s, 4 * s),
            pygame.math.Vector2(12 * s, 6 * s),
            pygame.math.Vector2(4 * s, 8 * s),

            # Lower fuselage
            pygame.math.Vector2(3 * s, 12 * s),

            # Left side (mirrored)
            pygame.math.Vector2(-3 * s, 12 * s),
            pygame.math.Vector2(-4 * s, 8 * s),

            # Lower wing (left side)
            pygame.math.Vector2(-12 * s, 6 * s),
            pygame.math.Vector2(-12 * s, 4 * s),
            pygame.math.Vector2(-4 * s, 4 * s),

            # Back fuselage (left)
            pygame.math.Vector2(-4 * s, 6 * s),
            pygame.math.Vector2(-8 * s, 8 * s),  # Tail tip left

            pygame.math.Vector2(-4 * s, 0),

            # Upper wing (left side)
            pygame.math.Vector2(-4 * s, -4 * s),
            pygame.math.Vector2(-12 * s, -4 * s),
            pygame.math.Vector2(-12 * s, -6 * s),
            pygame.math.Vector2(-4 * s, -8 * s),

            # Upper fuselage (left)
            pygame.math.Vector2(-3 * s, -12 * s),
        ]

    def rotate(self, direction):
        """
        Rotate the biplane

        Args:
            direction: int, -1 for left, 1 for right
        """
        self.rotation += direction * PlayerConfig.ROTATION_SPEED

    def apply_thrust(self):
        """Apply forward thrust in the direction the biplane is facing"""
        self.thrusting = True

        # Create thrust vector pointing up (negative Y in pygame)
        thrust_vector = pygame.math.Vector2(0, -PlayerConfig.THRUST_POWER)

        # Rotate thrust vector to face current rotation
        thrust_vector.rotate_ip(self.rotation)

        # Add to velocity
        self.velocity += thrust_vector

    def shoot(self):
        """
        Attempt to fire a bullet

        Returns:
            Bullet or None if on cooldown
        """
        from game.entities.bullet import Bullet
        from config import BulletConfig

        if self.shoot_cooldown > 0:
            return None

        # Set cooldown
        self.shoot_cooldown = BulletConfig.COOLDOWN

        # Calculate spawn position (front of plane)
        spawn_offset = pygame.math.Vector2(0, -20)
        spawn_offset.rotate_ip(self.rotation)
        bullet_pos = self.position + spawn_offset

        # Calculate direction
        direction = pygame.math.Vector2(0, -1)
        direction.rotate_ip(self.rotation)

        return Bullet(bullet_pos, direction, self.rotation)

    def update(self, dt):
        """
        Update biplane physics and state

        Args:
            dt: float, delta time in seconds
        """
        # Update cooldowns
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= dt

        if self.invulnerable_timer > 0:
            self.invulnerable_timer -= dt

        # Reset thrust flag
        self.thrusting = False

        # Apply drag
        self.velocity *= PlayerConfig.DRAG_FACTOR

        # Clamp to max speed
        self.velocity = clamp_magnitude(self.velocity, PlayerConfig.MAX_SPEED)

        # Update position
        self.position += self.velocity

        # Screen wrapping
        self.position = screen_wrap(self.position)

    def draw(self, surface):
        """
        Draw the biplane

        Args:
            surface: pygame.Surface
        """
        # Flashing effect during invulnerability
        if self.invulnerable_timer > 0:
            # Flash on/off every 0.1 seconds
            if int(self.invulnerable_timer * 10) % 2:
                return  # Skip drawing this frame

        # Transform vertices to world coordinates
        points = transform_polygon(self.vertices, self.position, self.rotation)

        # Draw neon white biplane
        draw_neon_polygon(surface, points, Colors.WHITE, width=2)

        # Draw thrust effect if thrusting
        if self.thrusting:
            self._draw_thrust_effect(surface)

    def _draw_thrust_effect(self, surface):
        """Draw a small thrust effect at the back of the plane"""
        # Thrust comes from the tail area
        thrust_offset = pygame.math.Vector2(0, 8 * (PlayerConfig.SIZE / 30))
        thrust_offset.rotate_ip(self.rotation)
        thrust_pos = self.position + thrust_offset

        # Small neon glow
        glow_radius = 4
        pygame.draw.circle(surface, Colors.CYAN, (int(thrust_pos.x), int(thrust_pos.y)), glow_radius)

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

    def take_damage(self):
        """
        Take damage and lose a life

        Returns:
            int, remaining lives
        """
        if self.invulnerable_timer > 0:
            return self.lives

        self.lives -= 1

        if self.lives > 0:
            self.respawn()

        return self.lives

    def respawn(self):
        """Respawn the biplane at the center with invulnerability"""
        self.position = pygame.math.Vector2(WindowConfig.WIDTH / 2, WindowConfig.HEIGHT / 2)
        self.velocity = pygame.math.Vector2(0, 0)
        self.rotation = 0
        self.invulnerable_timer = PlayerConfig.INVULN_DURATION
