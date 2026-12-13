<p align="center">
  <img src="images/heading.png" alt="Cursed Flappy Bird" width="600" align="center">
</p>

Cursed Flappy Bird is a small arcade game inspired by the original Flappy Bird, but with a darker atmosphere and a few twists of its own.

Instead of just avoiding pipes, you have to survive in a forest full of strange creatures. The longer you survive, the harder things get. Different enemies appear as you progress, and some of them have their own ways of attacking you.

I wanted to make something simple to play, but still challenging enough to keep you trying again after every game over.

## Gameplay

The game has three difficulty stages that gradually introduce new enemies.

- **Easy:** Watch out for trees and spiders.
- **Medium:** Bats and birds join the game, making it harder to avoid obstacles.
- **Hard:** Ghosts and other dangerous creatures appear. Some enemies can even target your position before attacking.

Your score increases as you survive. One mistake, however, can end your run.

The game also includes animated characters, background music, sound effects and a menu where you can choose your difficulty.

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

Or you can just play web version at [Cursed_Flappy-bird](https://maklandev.github.io/Flappy-bird_nightmare-edition/)

## AI Disclosure

AI was not used during the development of this project.
