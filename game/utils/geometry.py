"""
Geometry utilities for polygon transformations and neon rendering
"""
import pygame


def transform_polygon(vertices, position, rotation):
    """
    Transform a polygon's vertices by rotation and position

    Args:
        vertices: List of pygame.math.Vector2, relative to origin
        position: pygame.math.Vector2, world position
        rotation: float, rotation in degrees

    Returns:
        List of tuples (x, y) ready for pygame drawing
    """
    transformed = []
    for vertex in vertices:
        # Rotate vertex
        rotated = vertex.rotate(rotation)
        # Translate to world position
        world_pos = position + rotated
        transformed.append((world_pos.x, world_pos.y))

    return transformed


def draw_neon_polygon(surface, points, color, width=3):
    """
    Draw a neon-style polygon with outline effect

    Args:
        surface: pygame.Surface to draw on
        points: List of (x, y) tuples
        color: RGB tuple, main neon color
        width: int, outline thickness
    """
    if len(points) < 3:
        return

    # Draw filled dark interior for depth
    dark_color = tuple(max(0, c // 4) for c in color)
    pygame.draw.polygon(surface, dark_color, points)

    # Draw thick colored outline
    pygame.draw.polygon(surface, color, points, width)

    # Draw thin bright outline for glow effect
    bright_color = tuple(min(255, c + 50) for c in color)
    pygame.draw.polygon(surface, bright_color, points, 1)


def draw_neon_line(surface, start, end, color, width=3):
    """
    Draw a neon-style line

    Args:
        surface: pygame.Surface to draw on
        start: (x, y) tuple
        end: (x, y) tuple
        color: RGB tuple
        width: int, line thickness
    """
    # Draw thick colored line
    pygame.draw.line(surface, color, start, end, width)

    # Draw thin bright line for glow
    bright_color = tuple(min(255, c + 50) for c in color)
    pygame.draw.line(surface, bright_color, start, end, 1)


def draw_neon_circle(surface, center, radius, color, width=3):
    """
    Draw a neon-style circle

    Args:
        surface: pygame.Surface to draw on
        center: (x, y) tuple
        radius: float
        color: RGB tuple
        width: int, outline thickness
    """
    # Draw filled dark interior
    dark_color = tuple(max(0, c // 4) for c in color)
    pygame.draw.circle(surface, dark_color, center, radius)

    # Draw thick colored outline
    pygame.draw.circle(surface, color, center, radius, width)

    # Draw thin bright outline for glow
    bright_color = tuple(min(255, c + 50) for c in color)
    pygame.draw.circle(surface, bright_color, center, radius, 1)
