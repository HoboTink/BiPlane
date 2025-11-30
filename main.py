#!/usr/bin/env python3
"""
Neon Biplane: Asteroid Run
Main entry point
"""

from game.game_manager import GameManager


def main():
    """Initialize and run the game"""
    game = GameManager()
    game.run()


if __name__ == "__main__":
    main()
