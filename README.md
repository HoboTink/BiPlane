# Neon Biplane: Asteroid Run

An 80s-style asteroid shooter featuring a 1930s biplane in a neon-purple cyberpunk void.

![Neon Biplane](https://img.shields.io/badge/Python-3.13-blue.svg)
![Pygame](https://img.shields.io/badge/Pygame-2.6-green.svg)

## Features

- **Retro Arcade Gameplay**: Classic asteroid shooter mechanics with modern polish
- **Neon Cyberpunk Aesthetic**: Purple asteroids, white biplane, cyan bullets with glow effects
- **Wave-Based Progression**: Increasing difficulty with more asteroids each wave
- **Asteroid Splitting**: Large → Medium → Small debris system
- **Visual Effects**:
  - Animated starfield background
  - Particle explosion effects
  - Thrust trail particles
- **Full Game States**: Menu, Playing, Paused, and Game Over screens
- **Lives System**: 3 lives with invulnerability after respawn

## Installation

1. Clone the repository:
```bash
git clone https://github.com/HoboTink/BiPlane.git
cd BiPlane
```

2. Create a virtual environment and install dependencies:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. Run the game:
```bash
python main.py
```

## Controls

- **Arrow Keys**: Rotate left/right and thrust forward
- **SPACE**: Shoot bullets
- **P**: Pause game
- **ESC**: Quit

## Gameplay

- Survive waves of neon-purple asteroid debris
- Shoot asteroids to break them into smaller pieces
- Score points: Large (20), Medium (50), Small (100)
- Avoid collisions - you have 3 lives
- Each wave adds more asteroids

## Technical Details

- **Language**: Python 3.13
- **Framework**: Pygame 2.6
- **Architecture**: State machine + entity-component system
- **Collision Detection**: Separating Axis Theorem (SAT) for polygon accuracy

## Project Structure

```
BiPlane/
├── main.py                      # Entry point
├── config.py                    # Game configuration
├── game/
│   ├── game_manager.py          # Main loop and state management
│   ├── states/                  # Game states
│   ├── entities/                # Game objects (biplane, debris, bullets)
│   ├── systems/                 # Game systems (collision, waves, rendering)
│   └── utils/                   # Utilities (effects, starfield, geometry)
└── assets/
    └── sounds/                  # Future: sound effects
```

## Credits

Built with Python and Pygame. Generated with [Claude Code](https://claude.com/claude-code).

## License

MIT License - feel free to use and modify!
