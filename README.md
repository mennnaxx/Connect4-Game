# Connect Four - Tkinter GUI (Minimax AI)

Run from inside this folder:

    python -m pip install -r requirements.txt
    python main.py

## Ownership (one person per part)

| Member | Part | Files / functions |
|---|---|---|
| 1 | Foundations | config.py, board.py, main.py, run_game() |
| 2 | Game rules | game_rules.py, GUI finish_if_needed |
| 3 | Evaluation | evaluation.py, GUI restart_game |
| 4 | AI (Minimax) | ai.py, GUI change_difficulty |
| 5 | Interface building | gui.py imports + __init__ |
| 6 | Board drawing | GUI draw_board, handle_motion |
| 7 | Moves and turns | GUI handle_click, ai_move |

## Git workflow

- Never commit directly to `main`.
- One branch per member: `feature/memberN-name`.
- Edit only your own functions/files, then open a Pull Request.
- Merge order: 1 -> 2 & 3 -> 4 -> 5 & 6 -> 7.
- Run `git pull origin main` before you start and before every push.
