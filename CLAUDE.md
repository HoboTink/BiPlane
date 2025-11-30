# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the Game

```bash
# Setup (first time)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Run the game
python main.py
```

## Architecture Overview

### State Machine Pattern
The game uses a **state stack architecture** managed by `GameManager`:

- **State transitions**: Use `change_state()` to replace the current state entirely
- **State overlays**: Use `push_state()` / `pop_state()` for overlays (e.g., pause menu)
- **State lifecycle**: All states must implement `enter()`, `exit()`, `handle_event()`, `update()`, and `draw()` from `BaseState`

Game flow: `MenuState` → `PlayingState` ↔ `PausedState` → `GameOverState` → `MenuState`

The state stack allows rendering both the game and pause overlay simultaneously (see `GameManager.draw()`).

### Entity-Component-Like System
Entities inherit from the abstract `Entity` base class with required methods:
- `update(dt)` - Physics and state updates
- `draw(surface)` - Rendering with neon effects
- `get_collision_polygon()` - Returns world-space polygon for collision detection

All entities use `pygame.math.Vector2` for positions and velocities.

### Configuration-Driven Design
**All game constants live in `config.py`** organized by category:
- `WindowConfig` - Display settings
- `Colors` - Neon color palette
- `PlayerConfig`, `BulletConfig`, `DebrisConfig` - Gameplay tuning
- `WaveConfig` - Difficulty progression

**Never hardcode magic numbers** - add them to the appropriate config class.

### Collision Detection
Uses **Separating Axis Theorem (SAT)** in `game/systems/collision.py` for accurate polygon-to-polygon collision:
- All entities provide convex polygons via `get_collision_polygon()`
- Collision checking happens in `PlayingState._check_collisions()`
- Handles bullet-debris and player-debris interactions

### Visual Effects System
Two independent systems for visual polish:

1. **Starfield** (`game/utils/starfield.py`): Animated background stars
2. **ParticleSystem** (`game/utils/effects.py`):
   - `create_explosion()` - Debris destruction particles
   - `create_thrust_particle()` - Engine trail effect

Both are initialized and updated in `PlayingState`.

### Neon Rendering
All neon effects use multi-layer drawing in `game/utils/geometry.py`:
1. Dark filled interior (25% brightness)
2. Thick colored outline (width=2-3)
3. Bright highlight outline (width=1, +50 brightness)

Text uses similar technique in `game/systems/renderer.py` with 8-directional glow.

## Key Implementation Patterns

### Adding a New Entity
1. Inherit from `Entity` in `game/entities/`
2. Define vertices as `pygame.math.Vector2` relative to origin
3. Implement `get_collision_polygon()` returning transformed world vertices
4. Use `screen_wrap()` from `game/utils/vector_math.py` for edge wrapping
5. Draw using `draw_neon_polygon()` from `game/utils/geometry.py`

### Adding a New Game State
1. Create class in `game/states/` inheriting from `BaseState`
2. Implement all five abstract methods
3. Transition using `self.game_manager.change_state(NewState(self.game_manager))`
4. For overlays (like pause), use `push_state()` instead

### Modifying Game Balance
Edit `config.py` classes - no code changes needed:
- Player speed/rotation: `PlayerConfig`
- Debris difficulty: `DebrisConfig` (sizes, speeds, point values)
- Wave progression: `WaveConfig` (starting debris, increment per wave)

### Wave System
`WaveManager` in `game/systems/wave_manager.py`:
- Spawns debris at screen edges pointing generally inward
- Detects wave completion when `debris_list` is empty
- Auto-spawns next wave after `WAVE_DELAY` seconds
- Difficulty scales: `STARTING_DEBRIS + (wave - 1) * DEBRIS_PER_WAVE`

### Debris Splitting
`Debris.split()` returns list of smaller debris:
- Large → 2 Medium pieces
- Medium → 2 Small pieces
- Small → empty list (destroyed)

Split pieces inherit partial velocity from parent + random offset.

## Common Gotchas

- **Import order**: States import each other dynamically (inside methods) to avoid circular imports
- **Entity removal**: Always iterate over copies (`for item in list[:]`) when removing during iteration
- **Collision polygon**: Must transform vertices by both rotation AND position to world space
- **Delta time**: `dt` is in **seconds**, not milliseconds (calculated as `clock.tick(FPS) / 1000.0`)
- **Renderer singleton**: Use `get_renderer()` from `game/systems/renderer.py`, don't create multiple instances
