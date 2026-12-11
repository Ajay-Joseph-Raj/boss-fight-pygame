# Development History

These are the earlier versions of the game in the order I built them. Each file is a complete, runnable snapshot from that point. The code is untouched; only the filenames were changed to make the order clear.

Run any of them with `python <filename>` from this folder. The final game is [`../main.py`](../main.py).

| Stage | File | Original filename | What it added |
|-------|------|-------------------|---------------|
| 1 | `stage_01_window_and_square.py` | `main.py` | A window and a white square |
| 2 | `stage_02_player_drawing.py` | `player(drawing rectangle).py` | Almost identical to stage 1 (formatting only) |
| 3 | `stage_03_player_movement.py` | `player movement.py` | Arrow-key movement |
| 4 | `stage_04_arena_boundaries.py` | `movement rectangle 4.py` | White arena box and boundaries the player cannot cross |
| 5 | `stage_05_hp_display.py` | `hp displayed 5.py` | Player HP shown on screen |
| 6 | `stage_06_60fps_and_boss.py` | `converting to 60 fps 6.py` | 60 FPS frame limit, a boss rectangle, red player |
| 7 | `stage_07_projectile.py` | `projectile 7.py` | A falling bullet |
| 8 | `stage_08_collision_and_game_over.py` | `collision damage and game over 8 .py` | Bullet collision damage and a game-over state |
| Final | `../main.py` | `main.py` | Multiple bullets, aimed bullets, player shooting, boss HP, victory screen and restart |
