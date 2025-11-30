"""
Base state class for all game states
"""
from abc import ABC, abstractmethod


class BaseState(ABC):
    """Abstract base class for game states"""

    def __init__(self, game_manager):
        """
        Initialize state

        Args:
            game_manager: GameManager instance
        """
        self.game_manager = game_manager

    @abstractmethod
    def enter(self):
        """Called when entering this state"""
        pass

    @abstractmethod
    def exit(self):
        """Called when exiting this state"""
        pass

    @abstractmethod
    def handle_event(self, event):
        """
        Handle pygame event

        Args:
            event: pygame.event.Event
        """
        pass

    @abstractmethod
    def update(self, dt):
        """
        Update state logic

        Args:
            dt: float, delta time in seconds
        """
        pass

    @abstractmethod
    def draw(self, surface):
        """
        Draw state

        Args:
            surface: pygame.Surface
        """
        pass
