# Asteroids

A classic arcade-style Asteroids game written in Python with [pygame](https://www.pygame.org/). Fly a ship, shoot the asteroids, and don't get hit.

Built as a guided project from the [Boot.dev](https://www.boot.dev/) Asteroids guided project, a Python course.

## What I Learned

This project covered how to:

- Set up and install Pygame in a Python project
- Write a game loop that renders at 60 frames per second
- Handle keyboard input to move and rotate the player
- Manage game state with sprite groups
- Use object-oriented programming (classes, inheritance, overriding methods) to build game objects and the way they interact
- Detect collisions and respond to them (splitting asteroids, ending the game)

The course had 4 chapters: **Pygame** (setup), **Gameloop**, **Player**, and **Asteroids**.

## Features

- Ship that rotates and moves using vector math
- Asteroids that spawn continuously from every edge of the screen
- Shooting with a cooldown between shots
- Large asteroids split into two smaller, faster pieces when hit
- Circle-based collision detection
- JSONL logging of game state and events for debugging

## Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- pygame 2.6.1

## Getting Started

Clone the repository:

```bash
git clone https://github.com/beyuyar/asteroids.git
cd asteroids
```

### Using uv (recommended)

```bash
uv sync
uv run main.py
```

### Using pip

```bash
python3 -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install pygame==2.6.1
python main.py
```

## Controls

| Key     | Action          |
| ------- | --------------- |
| `W`     | Move forward    |
| `S`     | Move backward   |
| `A`     | Rotate left     |
| `D`     | Rotate right    |
| `Space` | Shoot           |

Close the window to quit. The game ends when an asteroid hits your ship.

## Project Structure

```
.
├── main.py            # Entry point and game loop
├── constants.py       # Screen size, speeds, radii, and other settings
├── circleshape.py     # Base class for all circular game objects
├── player.py          # Player ship: movement, rotation, shooting
├── shot.py            # Bullets fired by the player
├── asteroid.py        # Asteroid behavior and splitting
├── asteroidfield.py   # Spawns asteroids from the screen edges
└── logger.py          # Writes game_state.jsonl and game_events.jsonl
```

## Configuration

Gameplay values live in `constants.py`. Some you can tweak:

| Constant                         | Default | Description                       |
| -------------------------------- | ------- | --------------------------------- |
| `SCREEN_WIDTH` / `SCREEN_HEIGHT` | 1280 × 720 | Window size                    |
| `PLAYER_SPEED`                   | 200     | Ship movement speed               |
| `PLAYER_TURN_SPEED`              | 300     | Ship rotation speed (degrees/sec) |
| `PLAYER_SHOOT_SPEED`             | 500     | Bullet speed                      |
| `PLAYER_SHOOT_COOLDOWN_SECONDS`  | 0.3     | Delay between shots               |
| `ASTEROID_SPAWN_RATE_SECONDS`    | 0.8     | Time between asteroid spawns      |

## How It Works

All game objects inherit from `CircleShape`, a `pygame.sprite.Sprite` subclass with a position, velocity, and radius. Each frame, the game loop:

1. Updates every object in the `updatable` group with the frame's delta time
2. Checks for player–asteroid collisions (game over)
3. Checks for shot–asteroid collisions (asteroid splits, shot disappears)
4. Draws every object in the `drawable` group

The loop is capped at 60 FPS.

## Acknowledgments

- [Boot.dev](https://www.boot.dev/) for the project guide
- [pygame](https://www.pygame.org/) community
