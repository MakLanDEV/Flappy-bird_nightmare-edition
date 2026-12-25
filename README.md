<p align="center">
  <img src="images/heading.png" alt="Cursed Flappy Bird" width="600" align="center">
</p>

Cursed Flappy Bird is a game inspired by the original Flappy Bird, but it's scrarier and a little harder :)

Instead of just avoiding some stupid pipes, you have to survive in a forest full of terror and creatures. The longer you survive, the harder things get. Different enemies appear as you progress, and all enemies have their own ways of attacking you.

This is my second 2D game so please don't critisice. Good luck, you will need it.

## Gameplay

The game has three difficulty stages, each adds more enemies.

- **Easy:** Watch out for trees and spiders.
- **Medium:** Bats and birds join the game.
- **Hard:** Ghosts and other dangerous creatures appear.

The game also includes animated characters (The sekeleton animation looks terible btw), background music, sound effects and a menu.

<p align="center">
  <img src="images/preview.gif" alt="Cursed Flappy Bird gameplay" width="600">
</p>

## Controls

| Key | Action |
|---|---|
| Space | Make the bird jump |
| Enter | Start the game / Confirm selection |
| Up / Down | Navigate the menu |
| Escape | Return to the main menu |

## How This Was Made

The game was made using **Python** and **Pygame**.

I used Pygame for rendering, animations, input handling, sound and collision detection. The game also uses Python's `asyncio` for its main game loop.

A lot of the work went into getting the movement and collisions right, creating different enemy behaviours, and making the game run smoothly.

I developed the project on an Android tablet using Termux and Acode, which made performance and optimization an important part of the development process.

## How to Run the Game

1. Clone the repository:

   ```bash
   git clone https://github.com/MakLanDEV/Flappy-bird_nightmare-edition.git
   ```

2. Enter the project directory:

   ```bash
   cd Flappy-bird_nightmare-edition
   ```

3. Install Pygame:

   ```bash
   pip install pygame
   ```

4. Run the game:

   ```bash
   python main.py
   ```

**Make sure Python and Pygame are installed before running the game.**

## AI Disclosure

AI was not used for the game's code. Some game assets were inspired by AI-generated images, and AI assisted with pixel art..
