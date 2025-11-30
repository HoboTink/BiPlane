"""
Playing state - Active gameplay
"""
import pygame
from game.states.base_state import BaseState
from game.entities.biplane import Biplane
from game.systems.wave_manager import WaveManager
from game.systems.collision import check_collision
from game.systems.renderer import get_renderer
from game.utils.starfield import Starfield
from game.utils.effects import ParticleSystem
from config import Colors


class PlayingState(BaseState):
    """Active gameplay state"""

    def __init__(self, game_manager):
        """Initialize playing state"""
        super().__init__(game_manager)
        self.renderer = get_renderer()

        # Game entities
        self.player = None
        self.bullets = []
        self.debris_list = []

        # Game state
        self.wave_manager = None
        self.score = 0

        # Visual effects
        self.starfield = None
        self.particle_system = None

    def enter(self):
        """Enter playing state"""
        # Initialize game
        self.player = Biplane()
        self.bullets = []
        self.debris_list = []
        self.score = 0

        # Start wave manager
        self.wave_manager = WaveManager()
        self.debris_list = self.wave_manager.start_game()

        # Initialize visual effects
        self.starfield = Starfield(num_stars=150)
        self.particle_system = ParticleSystem()

    def exit(self):
        """Exit playing state"""
        pass

    def handle_event(self, event):
        """Handle events"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # Shoot bullet
                bullet = self.player.shoot()
                if bullet:
                    self.bullets.append(bullet)
            elif event.key == pygame.K_p:
                # Pause game
                from game.states.paused_state import PausedState
                self.game_manager.push_state(PausedState(self.game_manager))

    def update(self, dt):
        """Update gameplay"""
        # Handle continuous key presses
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.player.rotate(-1)
        if keys[pygame.K_RIGHT]:
            self.player.rotate(1)
        if keys[pygame.K_UP]:
            self.player.apply_thrust()

            # Create thrust particles
            if self.player.thrusting:
                # Particles emit from back of plane
                thrust_offset = pygame.math.Vector2(0, 12)
                thrust_offset.rotate_ip(self.player.rotation)
                particle_pos = self.player.position + thrust_offset

                # Direction opposite of thrust
                particle_dir = pygame.math.Vector2(0, 1)
                particle_dir.rotate_ip(self.player.rotation)

                self.particle_system.create_thrust_particle(particle_pos, particle_dir)

        # Update player
        self.player.update(dt)

        # Update bullets
        for bullet in self.bullets[:]:
            bullet.update(dt)
            if bullet.is_expired():
                self.bullets.remove(bullet)

        # Update debris
        for debris in self.debris_list:
            debris.update(dt)

        # Update wave manager
        new_debris = self.wave_manager.update(dt, self.debris_list)
        self.debris_list.extend(new_debris)

        # Update visual effects
        self.starfield.update(dt)
        self.particle_system.update(dt)

        # Check collisions
        self._check_collisions()

    def _check_collisions(self):
        """Check and handle all collisions"""
        # Bullet vs Debris collisions
        for bullet in self.bullets[:]:
            if bullet not in self.bullets:
                continue

            bullet_poly = bullet.get_collision_polygon()

            for debris in self.debris_list[:]:
                if debris not in self.debris_list:
                    continue

                debris_poly = debris.get_collision_polygon()

                if check_collision(bullet_poly, debris_poly):
                    # Remove bullet
                    if bullet in self.bullets:
                        self.bullets.remove(bullet)

                    # Remove debris and add score
                    if debris in self.debris_list:
                        self.debris_list.remove(debris)
                        self.score += debris.get_points()

                        # Create explosion effect
                        self.particle_system.create_explosion(
                            debris.position,
                            Colors.NEON_PURPLE,
                            num_particles=15
                        )

                        # Split debris into smaller pieces
                        smaller_debris = debris.split()
                        self.debris_list.extend(smaller_debris)

                    break  # Bullet is destroyed, move to next bullet

        # Player vs Debris collisions
        if self.player.invulnerable_timer <= 0:
            player_poly = self.player.get_collision_polygon()

            for debris in self.debris_list[:]:
                if debris not in self.debris_list:
                    continue

                debris_poly = debris.get_collision_polygon()

                if check_collision(player_poly, debris_poly):
                    # Player takes damage
                    lives = self.player.take_damage()

                    # Remove the debris that hit the player
                    if debris in self.debris_list:
                        self.debris_list.remove(debris)

                    # Check for game over
                    if lives <= 0:
                        from game.states.game_over_state import GameOverState
                        self.game_manager.change_state(
                            GameOverState(self.game_manager, self.score)
                        )

                    break  # Only one collision per frame

    def draw(self, surface):
        """Draw gameplay"""
        # Clear screen
        surface.fill(Colors.DARK_BG)

        # Draw starfield background
        self.starfield.draw(surface)

        # Draw particle effects (behind gameplay)
        self.particle_system.draw(surface)

        # Draw debris
        for debris in self.debris_list:
            debris.draw(surface)

        # Draw bullets
        for bullet in self.bullets:
            bullet.draw(surface)

        # Draw player biplane
        self.player.draw(surface)

        # Draw HUD
        self.renderer.draw_hud(
            surface,
            self.player.lives,
            self.score,
            self.wave_manager.current_wave
        )
