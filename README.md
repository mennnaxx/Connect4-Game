# Connect Four - Cyber Arena

A desktop implementation of the classic Connect Four game, developed using Python and Tkinter. The project features an interactive graphical interface and an AI opponent powered by the Minimax algorithm with Alpha-Beta Pruning.

## Features

- **Player vs AI:** Play against an intelligent AI opponent.
- **Player vs Player:** Play locally with a friend.
- **Three Difficulty Levels:** Choose between Easy, Medium, and Hard.
- **AI Intelligence:** Uses Minimax with Alpha-Beta Pruning to analyze possible moves.
- **Heuristic Evaluation:** Evaluates board positions based on winning opportunities and strategic advantages.
- **Interactive GUI:** Built with Tkinter and featuring a Cyber-themed design.
- **Sound Effects:** Audio feedback for game interactions.
- **Game Controls:** Restart matches, return to the main menu, and change difficulty.
- **Win & Draw Detection:** Automatically detects winning combinations and draw situations.

## AI Algorithm

The AI opponent uses **Minimax with Alpha-Beta Pruning**.

### Minimax

Minimax is a decision-making algorithm used in two-player games. It explores possible future moves to select the best move for the AI while assuming the opponent also plays optimally.

### Alpha-Beta Pruning

An optimization technique that reduces the number of game states explored by Minimax by eliminating branches that cannot influence the final decision.

### Heuristic Evaluation

When the search reaches its depth limit, the AI evaluates the board using:

- Center-column preference.
- Horizontal, vertical, and diagonal connections.
- Potential winning combinations.
- Blocking opponent opportunities.

### Difficulty Levels

| Difficulty | Search Depth |
|---|---:|
| Easy | 2 |
| Medium | 4 |
| Hard | 6 |

## Technologies Used

- **Python:** Core programming language.
- **Tkinter:** Graphical User Interface.
- **NumPy:** Board representation and numerical operations.
- **Minimax:** AI decision-making algorithm.
- **Alpha-Beta Pruning:** Search optimization.

## Project Structure

```text
ConnectFour/
│
├── main.py
├── gui.py
├── config.py
├── board.py
├── game_rules.py
├── evaluation.py
├── ai.py
│
└── README.md
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/ConnectFour.git
```

### 2. Navigate to the Project Directory

```bash
cd ConnectFour
```

### 3. Install Dependencies

```bash
pip install numpy
```

### 4. Run the Game

```bash
python main.py
```

## How to Play

1. Launch the application.
2. Choose your preferred game mode:
   - Player vs AI
   - Player vs Player
3. If playing against AI, select your preferred difficulty.
4. Click on any valid column to drop your disc.
5. Connect four discs horizontally, vertically, or diagonally to win.

### Game Rules

- The board consists of 6 rows and 7 columns.
- Players take turns dropping discs into columns.
- Discs occupy the lowest available position.
- The first player to connect four discs in a row wins.
- If the board fills up without a winner, the game ends in a draw.

## Design

The application features a Cyber Arena-inspired interface, including:

- Dark-themed interface.
- Neon cyan and gold accents.
- Distinct player colors.
- Interactive buttons and visual feedback.
- Dynamic piece previews.

## Authors

Developed as a Python game development project, combining graphical interface design, game logic, and Artificial Intelligence.

---

If you find this project interesting, feel free to star the repository.
