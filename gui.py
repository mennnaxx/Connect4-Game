import tkinter as tk
from tkinter import messagebox
import winsound

from config import (
    ROW_COUNT, COLUMN_COUNT, PLAYER, AI,
    PLAYER_PIECE, AI_PIECE, PADDING, PREVIEW_HEIGHT,
    DIFFICULTY_LEVELS, DEFAULT_DIFFICULTY,
    CYBER_BG, CYBER_PANEL, CYBER_CYAN, CYBER_GOLD,
    CYBER_RED, CYBER_AI_GOLD, CYBER_BORDER, CYBER_DARK_BTN, MUTED_TEXT
)
from board import (
    create_board, drop_piece, is_valid_location,
    get_next_open_row, get_valid_locations
)
from game_rules import winning_move
from ai import choose_ai_move



class Connect4GUI:

    # ===========================================================
    # OWNER: Member 5 - build the interface
    # ===========================================================
    def __init__(self, root):    
        pass

    # ===========================================================
    # OWNER: Member 6 - screens (menu + how-to-play)
    # ===========================================================
    def show_main_menu(self): 
        pass

    def show_how_to_play(self):
        pass

    # ===========================================================
    # OWNER: Member 1 - game start (PvP / PvAI)
    # ===========================================================

    def start_game_vs_ai(self):
        self.is_pvp = False
        self.setup_game_arena()

    def start_game_vs_player(self):
        self.is_pvp = True
        self.setup_game_arena()


    # ===========================================================
    # OWNER: Member 5 - build the interface
    # ===========================================================
    def setup_game_arena(self):
        pass

    def _style_dropdown(self, menu_widget, width):
        pass

    # ===========================================================
    # OWNER: Member 3 - sound engine + restart
    # ===========================================================
    def play_sound(self, kind="player"):
        pass

    def toggle_sound(self):
        pass

    def reset_game(self):
        pass

    # ===========================================================
    # OWNER: Member 4 - difficulty setting
    # ===========================================================
    def change_settings(self, _value=None):
        pass

    # ===========================================================
    # OWNER: Member 6 - graphics
    # ===========================================================
    def draw_cyber_piece(self, x1, y1, x2, y2, is_player):
        pass

    def draw_board(self):
        pass

    def handle_motion(self, event):
        pass

    # ===========================================================
    # OWNER: Member 2 - game end check
    # ===========================================================
    def finish_if_needed(self, piece):
        pass

    # ===========================================================
    # OWNER: Member 7 - moves and turns
    # ===========================================================
    def handle_click(self, event):
            if self.game_over:
                return
            if not self.is_pvp and self.turn != PLAYER:
                return
    
            col = event.x // self.arena_cell_size
            if not is_valid_location(self.board, col):
                return
    
            row = get_next_open_row(self.board, col)
            current_piece = PLAYER_PIECE if self.turn == PLAYER else AI_PIECE
    
            drop_piece(self.board, row, col, current_piece)
            self.play_sound("player" if self.turn == PLAYER else "ai")
            self.draw_board()
    
            if winning_move(self.board, current_piece):
                self.game_over = True
                winner_text = "YOU WIN! (RED NEON)" if self.turn == PLAYER else "PLAYER 2 WINS! (GOLD NEON)"
                self.turn_label.config(text=winner_text, fg=CYBER_RED if self.turn == PLAYER else CYBER_GOLD)
                self.play_sound("win")
                messagebox.showinfo("ARENA VICTORY", f"Match Concluded! {winner_text}")
                return
    
            if len(get_valid_locations(self.board)) == 0:
                self.game_over = True
                self.turn_label.config(text="ARENA DRAW — NO WINNER", fg=CYBER_CYAN)
                messagebox.showinfo("ARENA DRAW", "The grid is fully saturated! Match is a Draw.")
                return
    
            if self.is_pvp:
                self.turn = AI if self.turn == PLAYER else PLAYER
                turn_name = "PLAYER 1 (RED NEON)" if self.turn == PLAYER else "PLAYER 2 (GOLD NEON)"
                color = CYBER_RED if self.turn == PLAYER else CYBER_GOLD
                self.turn_label.config(text=f"CURRENT TURN: {turn_name}", fg=color)
                self.draw_board()
            else:
                self.turn = AI
                self.turn_label.config(text="AI THINKING...", fg=CYBER_GOLD)
                self.status_label.config(text=f"ARENA STATUS: AI TURN   |   LEVEL: {self.difficulty.upper()}")
                self.root.update_idletasks()
                # 500ms delay so player sound finishes cleanly before AI sound plays
                self.root.after(500, self.ai_move)

    def ai_move(self):
            if self.game_over:
                return
    
            depth = DIFFICULTY_LEVELS[self.difficulty]
            col = choose_ai_move(self.board, depth)
    
            if col is not None and is_valid_location(self.board, col):
                row = get_next_open_row(self.board, col)
                drop_piece(self.board, row, col, AI_PIECE)
                self.play_sound("ai")
                self.draw_board()
    
                self.status_label.config(
                    text=f"ARENA STATUS: READY   |   LEVEL: {self.difficulty.upper()}"
                )
    
                if winning_move(self.board, AI_PIECE):
                    self.game_over = True
                    self.turn_label.config(text="AI WINS! (GOLD NEON)", fg=CYBER_GOLD)
                    self.play_sound("win")
                    messagebox.showinfo("ARENA DEFEAT", "AI has Won the Match! Better luck next time.")
                    return
    
                if len(get_valid_locations(self.board)) == 0:
                    self.game_over = True
                    self.turn_label.config(text="ARENA DRAW — NO WINNER", fg=CYBER_CYAN)
                    messagebox.showinfo("ARENA DRAW", "The grid is fully saturated! Match is a Draw.")
                    return
    
            self.turn = PLAYER
            self.turn_label.config(text="YOUR TURN (RED NEON)", fg=CYBER_RED)
            self.draw_board()


# ===============================================================
# OWNER: Member 1 - run_game() - main entry point
# ===============================================================
def run_game():
    root = tk.Tk()
    Connect4GUI(root)
    root.mainloop()