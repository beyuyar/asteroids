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
- [uv](https://docs.astral.sh/uv/)
- pygame 2.6.1



## Controls

| Key     | Action          |
| ------- | --------------- |
| `W`     | Move forward    |
| `S`     | Move backward   |
| `A`     | Rotate left     |
| `D`     | Rotate right    |
| `Space` | Shoot           |

Close the window to quit. The game ends when an asteroid hits your ship.


## How It Works

All game objects inherit from `CircleShape`, a `pygame.sprite.Sprite` subclass with a position, velocity, and radius. Each frame, the game loop:

1. Updates every object in the `updatable` group with the frame's delta time
2. Checks for player–asteroid collisions (game over)
3. Checks for shot–asteroid collisions (asteroid splits, shot disappears)
4. Draws every object in the `drawable` group

The loop is capped at 60 FPS.

## Acknowledgments

- [Boot.dev](https://www.boot.dev/) for the project guide
