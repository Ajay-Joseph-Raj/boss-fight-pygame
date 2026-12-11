# Boss Fight

A 2D boss-fight game inspired by *Undertale*, built with Python and Pygame.

Move around the arena, dodge incoming projectiles, and shoot at the boss. The game ends when either the player's HP or the boss's HP reaches zero.

This is a personal learning project. The `development_history/` folder contains earlier versions that show how the game developed over time.

> **Disclaimer:** This is an unofficial fan-inspired project. It is not affiliated with or endorsed by Toby Fox or the creators of *Undertale*. It does not use *Undertale* assets.

## Features

- Move the player around a bordered arena using the arrow keys.
- Fight a boss with 50 HP while the player has 20 HP.
- Hold **Space** to fire cyan projectiles at the boss.
- Dodge two types of boss projectiles:
  - Purple projectiles that fall through the arena.
  - Yellow projectiles aimed toward the player's position.
- Take damage when a boss projectile hits the player.
- View the player's and boss's HP during the fight.
- Win by defeating the boss, or lose when the player's HP reaches zero.
- Press **R** to restart after the game ends.
- Runs in an 800 × 600 window with a 60 FPS game loop.

## Play the game

There are two ways to play:

- **Python version:** Follow the installation instructions below.
- **Browser version:** Open `index.html` in a web browser. This version can be played on PC and mobile.

## Controls

| Key | Action |
| --- | --- |
| Arrow keys | Move the player |
| Hold Space | Shoot at the boss |
| R | Restart after winning or losing |

## Requirements

- Python 3
- Pygame

The Python version also uses Python's built-in `random` and `math` modules.

## Run the Python version

1. Install Python 3: https://www.python.org/downloads/
2. Download or clone this repository.

   ```bash
   git clone https://github.com/Ajay-Joseph-Raj/boss-fight-pygame.git
   cd boss-fight-pygame
   ```

3. Install Pygame:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Run the game:

   ```bash
   python main.py
   ```

   On Windows, you can use `py -3 main.py` if needed.

## Project structure

```text
boss-fight-pygame/
├── main.py
├── index.html
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
├── development_history/
│   └── earlier versions
└── docs/
    └── screenshots/
```

## Development journey

The project started with a window displaying a basic square. I gradually added player movement, arena boundaries, an HP display, a game loop, a boss, projectiles, collision damage, and game-over logic.

The final Python version in `main.py` brings these parts together with multiple boss projectiles, aimed attacks, player shooting, boss HP, win and lose states, and restart functionality. Earlier stages are kept in `development_history/`.

## Screenshots

Screenshots or a short gameplay recording can be added to `docs/screenshots/`.

## What I learned

Building this project gave me practical experience with Python, Pygame, keyboard input, game loops, movement, collision detection, projectiles, and basic game-state management.

## License

See the `LICENSE` file for license details.
