# Asteroids

A simple Asteroids-inspired arcade game built with Python and Pygame.

## Features

- Player-controlled ship
- Arrow key and WASD movement
- Shooting with a cooldown
- Random asteroid spawning
- Asteroid splitting after collisions
- Player and asteroid collision detection
- Frame-rate-independent movement
- State and event logging

## Requirements

- Python 3.10+ (as of Decemeber 2026, pygame does **not** support python 3.14 and above)
- Pygame

## Installation

```bash
git clone https://github.com/CR0M0/space_shooter_pygame.git
cd Asteroids
python -m venv .venv
```

Activate the virtual environment:

```bash
# Linux/macOS
source .venv/bin/activate
```

```powershell
# Windows
.venv\Scripts\Activate.ps1
```

Install Pygame:

```bash
pip install pygame
```

## Running the Game

```bash
cd Asteroids
python main.py
```

## Controls

| Action | Keys |
|---|---|
| Rotate left | `A` or Left Arrow |
| Rotate right | `D` or Right Arrow |
| Move forward | `W` or Up Arrow |
| Move backward | `S` or Down Arrow |
| Shoot | Space |

## Gameplay

Avoid colliding with asteroids. Press Space to fire shots; large asteroids split into smaller asteroids, while the smallest asteroids are destroyed.

## Project Structure

```text
Asteroids/
├── main.py          # Initializes and runs the game
├── player.py        # Player controls and shooting
├── asteroid.py      # Asteroid behavior and splitting
├── asteroidfield.py # Asteroid spawning
├── shot.py          # Projectile behavior
├── circleshape.py   # Shared circular-sprite functionality
├── constants.py     # Game settings
└── logger.py        # Game state and event logging
```

## Logging

The game writes runtime information to:

- `game_state.jsonl` — periodic game state snapshots
- `game_events.jsonl` — collision and asteroid split events
