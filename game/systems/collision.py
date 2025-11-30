"""
Collision detection system using Separating Axis Theorem (SAT)
"""
import pygame


def project_polygon(polygon, axis):
    """
    Project a polygon onto an axis

    Args:
        polygon: List of pygame.math.Vector2
        axis: pygame.math.Vector2, normalized axis

    Returns:
        tuple (min, max) projection values
    """
    # Project first vertex
    first_projection = polygon[0].dot(axis)
    min_proj = first_projection
    max_proj = first_projection

    # Project remaining vertices
    for vertex in polygon[1:]:
        projection = vertex.dot(axis)
        min_proj = min(min_proj, projection)
        max_proj = max(max_proj, projection)

    return min_proj, max_proj


def projections_overlap(proj1, proj2):
    """
    Check if two projections overlap

    Args:
        proj1: tuple (min, max)
        proj2: tuple (min, max)

    Returns:
        bool
    """
    min1, max1 = proj1
    min2, max2 = proj2

    # No overlap if one projection is completely before the other
    if max1 < min2 or max2 < min1:
        return False

    return True


def check_collision(polygon1, polygon2):
    """
    Check collision between two convex polygons using SAT

    Args:
        polygon1: List of pygame.math.Vector2
        polygon2: List of pygame.math.Vector2

    Returns:
        bool, True if polygons collide
    """
    if len(polygon1) < 3 or len(polygon2) < 3:
        return False

    # Test both polygons
    for polygon in [polygon1, polygon2]:
        # For each edge in the polygon
        for i in range(len(polygon)):
            # Get edge
            vertex1 = polygon[i]
            vertex2 = polygon[(i + 1) % len(polygon)]
            edge = vertex2 - vertex1

            # Get perpendicular axis (normal to edge)
            axis = pygame.math.Vector2(-edge.y, edge.x)

            # Normalize axis (handle zero-length edges)
            if axis.length() > 0:
                axis = axis.normalize()
            else:
                continue

            # Project both polygons onto axis
            proj1 = project_polygon(polygon1, axis)
            proj2 = project_polygon(polygon2, axis)

            # If projections don't overlap, polygons don't collide
            if not projections_overlap(proj1, proj2):
                return False

    # All axes had overlapping projections, so polygons collide
    return True


def circle_collision(pos1, radius1, pos2, radius2):
    """
    Simple circle-to-circle collision detection

    Args:
        pos1: pygame.math.Vector2
        radius1: float
        pos2: pygame.math.Vector2
        radius2: float

    Returns:
        bool
    """
    distance = pos1.distance_to(pos2)
    return distance < (radius1 + radius2)
