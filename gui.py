import tkinter as tk
from tkinter import ttk

from config import (
    ROW_COUNT, COLUMN_COUNT, CELL_SIZE, PADDING,
    BOARD_COLOR, BACKGROUND_COLOR, PLAYER_COLOR,
    AI_COLOR, EMPTY_COLOR, TEXT_COLOR,
    PLAYER_PIECE, AI_PIECE, PREVIEW_HEIGHT,
    DIFFICULTY_LEVELS, DEFAULT_DIFFICULTY
)

from board import (
    create_board, drop_piece, is_valid_location,
    get_next_open_row, get_valid_locations
)

from game_rules import winning_move
from ai import minimax_pruned


class ConnectFourGUI:

    # ---------------------------------------------------------------
    # Member 5 - Interface building
    # ---------------------------------------------------------------
    def __init__(self, root):
        # TODO (Member 5): window setup, title, status label, canvas,
        # controls (Restart button, Difficulty dropdown), event bindings.
        # Must define: self.root, self.board, self.game_over, self.ai_thinking,
        # self.difficulty, self.status, self.canvas, self.difficulty_box
        pass


    # ---------------------------------------------------------------
    # Member 6 - Board drawing
    # ---------------------------------------------------------------
    def draw_board(self, preview_col=None):
        # TODO (Member 6): draw board, slots, and hover preview piece
        pass


    def handle_motion(self, event):
        # TODO (Member 6): convert mouse x to column and redraw with preview
        pass


    # ---------------------------------------------------------------
    # Member 7 - Moves and turns
    # ---------------------------------------------------------------
    def handle_click(self, event):
        # TODO (Member 7): player move, then schedule self.ai_move
        pass


    def ai_move(self):
        # TODO (Member 7): call minimax_pruned, drop AI piece, check result
        pass


    # ---------------------------------------------------------------
    # Member 2 - Win / draw handling in the GUI
    # ---------------------------------------------------------------
    def finish_if_needed(self, piece):
        # TODO (Member 2): announce win/draw, set self.game_over, return True/False
        pass


    # ---------------------------------------------------------------
    # Member 4 - Difficulty change
    # ---------------------------------------------------------------
    def change_difficulty(self, event=None):
        # TODO (Member 4): read dropdown, restart game, update status text
        pass


    # ---------------------------------------------------------------
    # Member 3 - Restart
    # ---------------------------------------------------------------
    def restart_game(self):
        # TODO (Member 3): reset board and game flags, update status, redraw
        pass


# Member 1
def run_game():
    root = tk.Tk()
    ConnectFourGUI(root)
    root.mainloop()
