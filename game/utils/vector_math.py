"""
Vector math utilities and helpers
"""
import pygame
from config import WindowConfig


def rotate_point(point, angle_degrees):
    """
    Rotate a point (Vector2) around the origin by angle_degrees

    Args:
        point: pygame.math.Vector2
        angle_degrees: float, angle in degrees

    Returns:
        pygame.math.Vector2, rotated point
    """
    rotated = point.copy()
    rotated.rotate_ip(angle_degrees)
    return rotated


def screen_wrap(position):
    """
    Wrap position around screen edges

    Args:
        position: pygame.math.Vector2

    Returns:
        pygame.math.Vector2, wrapped position
    """
    x = position.x
    y = position.y

    # Wrap horizontally
    if x < 0:
        x = WindowConfig.WIDTH
    elif x > WindowConfig.WIDTH:
        x = 0

    # Wrap vertically
    if y < 0:
        y = WindowConfig.HEIGHT
    elif y > WindowConfig.HEIGHT:
        y = 0

    return pygame.math.Vector2(x, y)


def clamp_magnitude(vector, max_magnitude):
    """
    Clamp a vector's magnitude to a maximum value

    Args:
        vector: pygame.math.Vector2
        max_magnitude: float

    Returns:
        pygame.math.Vector2, clamped vector
    """
    if vector.length() > max_magnitude:
        return vector.normalize() * max_magnitude
    return vector
