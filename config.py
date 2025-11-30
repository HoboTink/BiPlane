"""
Neon Biplane: Asteroid Run
Game Configuration and Constants
"""

# Window Configuration
class WindowConfig:
    WIDTH = 1280
    HEIGHT = 720
    FPS = 60
    FULLSCREEN = False  # Fixed windowed mode
    TITLE = "NEON BIPLANE: ASTEROID RUN"


# Color Palette (Neon Cyberpunk)
class Colors:
    BLACK = (0, 0, 0)
    DARK_BG = (10, 10, 15)
    NEON_PURPLE = (200, 50, 255)
    NEON_PINK = (255, 50, 150)
    WHITE = (255, 255, 255)
    CYAN = (50, 200, 255)
    DARK_PURPLE = (100, 25, 128)


# Player Configuration
class PlayerConfig:
    ROTATION_SPEED = 4.5  # degrees per frame at 60 FPS
    THRUST_POWER = 0.25
    MAX_SPEED = 8.0
    DRAG_FACTOR = 0.98
    SIZE = 30  # biplane length
    STARTING_LIVES = 3
    INVULN_DURATION = 2.0  # seconds


# Bullet Configuration
class BulletConfig:
    SPEED = 10.0
    LIFETIME = 2.0  # seconds
    COOLDOWN = 0.15  # seconds between shots
    SIZE = 4  # bullet length
    COLOR = Colors.CYAN


# Debris Configuration
class DebrisConfig:
    LARGE_SIZE = 80
    MEDIUM_SIZE = 40
    SMALL_SIZE = 20

    LARGE_SPEED_RANGE = (0.5, 1.5)
    MEDIUM_SPEED_RANGE = (1.0, 2.5)
    SMALL_SPEED_RANGE = (1.5, 3.5)

    LARGE_POINTS = 20
    MEDIUM_POINTS = 50
    SMALL_POINTS = 100

    SPLIT_COUNT = 2  # number of pieces when split
    ROTATION_SPEED_RANGE = (0.5, 2.0)  # degrees per frame


# Wave Configuration
class WaveConfig:
    # Base progression
    STARTING_DEBRIS = 4
    DEBRIS_PER_WAVE = 2  # additional debris per wave
    WAVE_DELAY = 2.0  # seconds between waves
    MAX_WAVES = 20  # optional cap
    MAX_DEBRIS_PER_WAVE = 30  # maximum debris in a single wave

    # Speed scaling
    SPEED_INCREASE_PER_WAVE = 0.08  # 8% speed increase per wave
    MAX_SPEED_MULTIPLIER = 2.5  # cap at 2.5x base speed

    # Special wave patterns
    BELT_WAVES = [3, 6, 9, 12, 15, 18]  # Asteroid belt pattern (all from one edge)
    CROSSFIRE_WAVES = [5, 10, 15]  # Crossfire pattern (opposite pairs)
    BREATHER_WAVES = [7, 14]  # Easier waves with bonus points (tension release)
