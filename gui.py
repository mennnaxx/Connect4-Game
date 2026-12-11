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
        self.root = root
        self.root.title("CONNECT 4 — CYBER ARENA")
        self.root.configure(bg=CYBER_BG)

        # Center Window On Screen
        window_width = 860
        window_height = 680
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        root.geometry(f"{window_width}x{window_height}+{x}+{y}")
        root.resizable(False, False)

        # Game State
        self.board = create_board()
        self.game_over = False
        self.turn = PLAYER
        self.hover_col = COLUMN_COUNT // 2
        self.difficulty = DEFAULT_DIFFICULTY
        self.sound_enabled = True
        self.is_pvp = False

        self.current_frame = None
        self.show_main_menu()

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
        if self.current_frame:
            self.current_frame.destroy()

        self.current_frame = tk.Frame(self.root, bg=CYBER_BG)
        self.current_frame.pack(fill="both", expand=True)

        self.board = create_board()
        self.game_over = False
        self.turn = PLAYER

        header_frame = tk.Frame(
            self.current_frame, bg=CYBER_PANEL,
            highlightbackground=CYBER_BORDER, highlightthickness=1,
            padx=15, pady=8
        )
        header_frame.pack(fill="x", padx=20, pady=(10, 5))

        mode_text = "CYBER ARENA: PLAYER VS AI" if not self.is_pvp else "CYBER ARENA: PLAYER VS PLAYER"
        self.title_label = tk.Label(
            header_frame, text=mode_text,
            font=("Segoe UI Black", 14, "bold"),
            bg=CYBER_PANEL, fg=CYBER_CYAN
        )
        self.title_label.pack(side="top")

        self.turn_label = tk.Label(
            header_frame, text="YOUR TURN (RED NEON)",
            font=("Segoe UI", 10, "bold"),
            bg=CYBER_PANEL, fg=CYBER_RED
        )
        self.turn_label.pack(side="top", pady=(2, 0))

        board_frame = tk.Frame(
            self.current_frame, bg=CYBER_PANEL,
            highlightbackground=CYBER_CYAN, highlightthickness=1,
            padx=15, pady=10
        )
        board_frame.pack(padx=20, pady=5)

        cell_size = 56
        self.arena_cell_size = cell_size
        self.width = COLUMN_COUNT * cell_size
        self.height = PREVIEW_HEIGHT + ROW_COUNT * cell_size

        self.canvas = tk.Canvas(
            board_frame, width=self.width, height=self.height,
            bg=CYBER_PANEL, highlightthickness=0
        )
        self.canvas.pack()

        controls_frame = tk.Frame(
            self.current_frame, bg=CYBER_PANEL,
            highlightbackground=CYBER_BORDER, highlightthickness=1,
            padx=12, pady=6
        )
        controls_frame.pack(fill="x", padx=20, pady=5)

        menu_f = tk.Frame(controls_frame, bg=CYBER_GOLD, padx=1, pady=1)
        menu_f.pack(side="left", padx=(0, 10))
        tk.Button(
            menu_f, text="Menu", font=("Segoe UI", 9, "bold"),
            bg=CYBER_DARK_BTN, fg=CYBER_GOLD, activebackground="#1E3224",
            relief="flat", padx=10, pady=3, cursor="hand2", command=self.show_main_menu
        ).pack()

        restart_f = tk.Frame(controls_frame, bg=CYBER_CYAN, padx=1, pady=1)
        restart_f.pack(side="left", padx=(0, 14))
        self.restart_btn = tk.Button(
            restart_f, text="Restart", font=("Segoe UI", 9, "bold"),
            bg=CYBER_DARK_BTN, fg=CYBER_CYAN, activebackground="#152B4E",
            relief="flat", padx=12, pady=3, cursor="hand2", command=self.reset_game
        )
        self.restart_btn.pack()

        if not self.is_pvp:
            tk.Label(
                controls_frame, text="Level:", font=("Segoe UI", 9, "bold"),
                bg=CYBER_PANEL, fg="#88A0C4"
            ).pack(side="left", padx=(0, 6))

            self.diff_var = tk.StringVar(value=self.difficulty)
            self.diff_menu = tk.OptionMenu(
                controls_frame, self.diff_var, *DIFFICULTY_LEVELS.keys(),
                command=self.change_settings
            )
            self._style_dropdown(self.diff_menu, width=8)
            self.diff_menu.pack(side="left", padx=(0, 12))

        sound_f = tk.Frame(controls_frame, bg=CYBER_CYAN, padx=1, pady=1)
        sound_f.pack(side="right")
        self.sound_btn = tk.Button(
            sound_f, text="🔊 Sound: ON" if self.sound_enabled else "🔇 Sound: OFF",
            font=("Segoe UI", 9, "bold"), bg=CYBER_DARK_BTN,
            fg=CYBER_CYAN if self.sound_enabled else MUTED_TEXT,
            activebackground="#152B4E", relief="flat", padx=10, pady=3,
            cursor="hand2", command=self.toggle_sound
        )
        self.sound_btn.pack()

        # Clean Status Bar (No Visited Nodes or Compute Time)
        status_frame = tk.Frame(
            self.current_frame, bg=CYBER_PANEL,
            highlightbackground=CYBER_BORDER, highlightthickness=1,
            padx=14, pady=6
        )
        status_frame.pack(fill="x", padx=20, pady=(5, 12))

        mode_status = f"LEVEL: {self.difficulty.upper()}" if not self.is_pvp else "MODE: 2 PLAYERS"
        self.status_label = tk.Label(
            status_frame,
            text=f"ARENA STATUS: READY   |   {mode_status}",
            font=("Consolas", 9, "bold"), bg=CYBER_PANEL, fg=MUTED_TEXT
        )
        self.status_label.pack()

        self.canvas.bind("<Motion>", self.handle_motion)
        self.canvas.bind("<Button-1>", self.handle_click)

        self.draw_board()

    def _style_dropdown(self, menu_widget, width):
         menu_widget.config(
            font=("Segoe UI", 9, "bold"),
            bg=CYBER_DARK_BTN, fg=CYBER_CYAN,
            activebackground="#152B4E", activeforeground="#FFFFFF",
            highlightthickness=1, highlightbackground=CYBER_BORDER,
            relief="flat", width=width, cursor="hand2"
        )
         menu_widget["menu"].config(
            font=("Segoe UI", 9),
            bg=CYBER_DARK_BTN, fg=CYBER_CYAN,
            activebackground=CYBER_CYAN, activeforeground=CYBER_DARK_BTN,
            tearoff=0
        )

    # ===========================================================
    # OWNER: Member 3 - sound engine + restart
    # ===========================================================
    def play_sound(self, kind="player"):
        if not self.sound_enabled:
            return
        try:
            if kind == "player":
                winsound.PlaySound("SystemAsterisk", winsound.SND_ALIAS | winsound.SND_ASYNC)
            elif kind == "ai":
                winsound.PlaySound("SystemHand", winsound.SND_ALIAS | winsound.SND_ASYNC)
            elif kind == "win":
                winsound.PlaySound("SystemExclamation", winsound.SND_ALIAS | winsound.SND_ASYNC)
        except RuntimeError:
            pass

    def toggle_sound(self):
        self.sound_enabled = not self.sound_enabled
        self.sound_btn.config(
            text="🔊 Sound: ON" if self.sound_enabled else "🔇 Sound: OFF",
            fg=CYBER_CYAN if self.sound_enabled else MUTED_TEXT
        )

    def reset_game(self):
        self.board = create_board()
        self.game_over = False
        self.turn = PLAYER
        self.turn_label.config(text="YOUR TURN (RED NEON)", fg=CYBER_RED)
        mode_status = f"LEVEL: {self.difficulty.upper()}" if not self.is_pvp else "MODE: 2 PLAYERS"
        self.status_label.config(text=f"ARENA STATUS: READY   |   {mode_status}")
        self.draw_board()

    # ===========================================================
    # OWNER: Member 4 - difficulty setting
    # ===========================================================
    def change_settings(self, _value=None):
         if self.is_pvp:
            return
         self.difficulty = self.diff_var.get()
         self.status_label.config(
            text=f"ARENA STATUS: READY   |   LEVEL: {self.difficulty.upper()}"
        )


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
        if winning_move(self.board, piece):
            self.game_over = True
            if piece == PLAYER_PIECE:
                winner_text = "YOU WIN! (RED NEON)"
                color = CYBER_RED
                title = "ARENA VICTORY"
                msg = f"Match Concluded! {winner_text}"
            elif self.is_pvp:
                winner_text = "PLAYER 2 WINS! (GOLD NEON)"
                color = CYBER_GOLD
                title = "ARENA VICTORY"
                msg = f"Match Concluded! {winner_text}"
            else:
                winner_text = "AI WINS! (GOLD NEON)"
                color = CYBER_GOLD
                title = "ARENA DEFEAT"
                msg = "AI has Won the Match! Better luck next time."

            self.turn_label.config(text=winner_text, fg=color)
            self.play_sound("win")
            messagebox.showinfo(title, msg)
            return True

        if len(get_valid_locations(self.board)) == 0:
            self.game_over = True
            self.turn_label.config(text="ARENA DRAW — NO WINNER", fg=CYBER_CYAN)
            messagebox.showinfo("ARENA DRAW", "The grid is fully saturated! Match is a Draw.")
            return True

        return False

    # ===========================================================
    # OWNER: Member 7 - moves and turns
    # ===========================================================
    def handle_click(self, event):
        pass

    def ai_move(self):
        pass


# ===============================================================
# OWNER: Member 1 - run_game() - main entry point
# ===============================================================
def run_game():
    root = tk.Tk()
    Connect4GUI(root)
    root.mainloop()