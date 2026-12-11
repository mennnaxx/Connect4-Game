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
            if self.current_frame:
                self.current_frame.destroy()
    
            self.current_frame = tk.Frame(self.root, bg=CYBER_BG)
            self.current_frame.pack(fill="both", expand=True)
    
            canvas = tk.Canvas(self.current_frame, bg=CYBER_BG, highlightthickness=0)
            canvas.pack(fill="both", expand=True)
    
            w, h = 860, 680
            for i in range(0, w, 40):
                canvas.create_line(i, 0, i, h, fill="#0A1428", width=1)
            for j in range(0, h, 40):
                canvas.create_line(0, j, w, j, fill="#0A1428", width=1)
    
            accents = [
                (20, 20, 60, 20, 20, 60),
                (w - 20, 20, w - 60, 20, w - 20, 60),
                (20, h - 20, 60, h - 20, 20, h - 60),
                (w - 20, h - 20, w - 60, h - 20, w - 20, h - 60)
            ]
            for x1, y1, x2, y2, x3, y3 in accents:
                canvas.create_line(x1, y1, x2, y2, fill=CYBER_CYAN, width=2)
                canvas.create_line(x1, y1, x3, y3, fill=CYBER_CYAN, width=2)
    
            cx = w // 2
            canvas.create_oval(cx - 40, 75, cx + 40, 115, outline=CYBER_CYAN, width=2)
            canvas.create_polygon(
                cx, 60, cx - 30, 85, cx - 30, 105, cx, 130, cx + 30, 105, cx + 30, 85,
                outline=CYBER_CYAN, fill="", width=2
            )
            canvas.create_line(cx - 60, 95, cx - 90, 95, fill=CYBER_CYAN, width=1)
            canvas.create_line(cx + 60, 95, cx + 90, 95, fill=CYBER_CYAN, width=1)
    
            canvas.create_text(cx, 160, text="CONNECT 4", font=("Segoe UI Black", 38, "bold"), fill=CYBER_CYAN)
            canvas.create_text(cx, 210, text="—   C Y B E R   A R E N A   —", font=("Segoe UI Semibold", 16, "bold"), fill=CYBER_GOLD)
    
            btn_frame = tk.Frame(canvas, bg=CYBER_BG)
            canvas.create_window(cx, 390, window=btn_frame, anchor="center")
    
            def create_cyber_btn(parent, text, command, color=CYBER_CYAN):
                f = tk.Frame(parent, bg=CYBER_BORDER, padx=2, pady=2)
                b = tk.Button(
                    f, text=text, font=("Segoe UI", 12, "bold"),
                    bg=CYBER_DARK_BTN, fg=color, activebackground="#152B4E",
                    activeforeground="#FFFFFF", relief="flat", width=22, pady=8,
                    cursor="hand2", command=command
                )
                b.pack()
                b.bind("<Enter>", lambda e: b.config(bg="#1A335C", fg="#FFFFFF"))
                b.bind("<Leave>", lambda e: b.config(bg=CYBER_DARK_BTN, fg=color))
                return f
    
            create_cyber_btn(btn_frame, "PLAYER VS AI", self.start_game_vs_ai, CYBER_CYAN).pack(pady=7)
            create_cyber_btn(btn_frame, "PLAYER VS PLAYER", self.start_game_vs_player, CYBER_CYAN).pack(pady=7)
            create_cyber_btn(btn_frame, "HOW TO PLAY", self.show_how_to_play, CYBER_GOLD).pack(pady=7)
            create_cyber_btn(btn_frame, "EXIT", self.root.quit, "#FF4B6B").pack(pady=7)
    
            canvas.create_rectangle(40, h - 45, w - 40, h - 40, fill=CYBER_BORDER, outline="")
            canvas.create_text(
                cx, h - 25,
                text="SYSTEM STATUS: ONLINE   |   CONNECT 4 — CYBER ARENA",
                font=("Consolas", 9, "bold"), fill=MUTED_TEXT
            )

    def show_how_to_play(self):
            if self.current_frame:
                self.current_frame.destroy()
    
            self.current_frame = tk.Frame(self.root, bg=CYBER_BG)
            self.current_frame.pack(fill="both", expand=True)
    
            tk.Label(
                self.current_frame, text="HOW TO PLAY — CYBER RULES",
                font=("Segoe UI Black", 20, "bold"), bg=CYBER_BG, fg=CYBER_GOLD
            ).pack(pady=(40, 20))
    
            info_box = tk.Frame(
                self.current_frame, bg=CYBER_PANEL,
                highlightbackground=CYBER_CYAN, highlightthickness=1,
                padx=25, pady=25
            )
            info_box.pack(padx=60, fill="both", expand=True)
    
            rules = [
                "• Object: Connect 4 of your discs in a row (horizontally, vertically, or diagonally).",
                "• Player (Red Neon) drops a disc into any column from the top.",
                "• AI (Gold Neon) evaluates board positions to make smart strategic moves.",
                "• Choose difficulty: Easy, Medium, or Hard.",
                "• First player to align 4 connected discs Wins the Arena."
            ]
    
            for rule in rules:
                tk.Label(
                    info_box, text=rule, font=("Segoe UI", 11),
                    bg=CYBER_PANEL, fg="#A2B6D4", anchor="w", justify="left"
                ).pack(fill="x", pady=7)
    
            back_f = tk.Frame(self.current_frame, bg=CYBER_GOLD, padx=2, pady=2)
            back_f.pack(pady=25)
            tk.Button(
                back_f, text="BACK TO MAIN MENU", font=("Segoe UI", 11, "bold"),
                bg=CYBER_DARK_BTN, fg=CYBER_GOLD, activebackground="#1E3224",
                activeforeground="#FFFFFF", relief="flat", padx=20, pady=6,
                cursor="hand2", command=self.show_main_menu
            ).pack()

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
            color = CYBER_RED if is_player else CYBER_AI_GOLD
            glow_color = "#FF7B96" if is_player else "#FFE875"
            center_color = "#FFD0D8" if is_player else "#FFF7D1"
    
            self.canvas.create_oval(x1 - 1, y1 - 1, x2 + 1, y2 + 1, outline=color, width=2)
            self.canvas.create_oval(x1 + 1, y1 + 1, x2 - 1, y2 - 1, fill=color, outline="")
    
            r_width = x2 - x1
            pad = r_width * 0.18
            self.canvas.create_oval(x1 + pad, y1 + pad, x2 - pad, y2 - pad, fill=glow_color, outline="")
    
            pad2 = r_width * 0.35
            self.canvas.create_oval(x1 + pad2, y1 + pad2 * 0.8, x2 - pad2 * 1.3, y2 - pad2 * 1.3, fill=center_color, outline="")

    def draw_board(self):
            self.canvas.delete("all")
            cs = self.arena_cell_size
    
            if not self.game_over and self.hover_col is not None:
                if self.turn == PLAYER or self.is_pvp:
                    cx = self.hover_col * cs + cs // 2
                    cy = (PREVIEW_HEIGHT - 6) // 2
                    r = (cs // 2) - PADDING - 1
                    is_p1 = (self.turn == PLAYER)
                    self.draw_cyber_piece(cx - r, cy - r, cx + r, cy + r, is_p1)
    
                    ay = PREVIEW_HEIGHT - 4
                    self.canvas.create_polygon(
                        cx, ay, cx - 6, ay - 8, cx + 6, ay - 8,
                        fill=CYBER_CYAN if is_p1 else CYBER_GOLD, outline=""
                    )
    
            by1 = PREVIEW_HEIGHT
            by2 = self.height
            self.canvas.create_rectangle(0, by1, self.width, by2, fill="#080E1A", outline=CYBER_CYAN, width=2)
    
            for c in range(1, COLUMN_COUNT):
                self.canvas.create_line(c * cs, by1, c * cs, by2, fill="#111E36", width=1)
            for r in range(1, ROW_COUNT):
                self.canvas.create_line(0, by1 + r * cs, self.width, by1 + r * cs, fill="#111E36", width=1)
    
            for c in range(COLUMN_COUNT):
                for r in range(ROW_COUNT):
                    draw_row = ROW_COUNT - 1 - r
                    x1 = c * cs + PADDING
                    y1 = PREVIEW_HEIGHT + draw_row * cs + PADDING
                    x2 = (c + 1) * cs - PADDING
                    y2 = PREVIEW_HEIGHT + (draw_row + 1) * cs - PADDING
    
                    cell = self.board[r][c]
                    if cell == PLAYER_PIECE:
                        self.draw_cyber_piece(x1, y1, x2, y2, True)
                    elif cell == AI_PIECE:
                        self.draw_cyber_piece(x1, y1, x2, y2, False)
                    else:
                        self.canvas.create_oval(x1, y1, x2, y2, fill="#05080E", outline="#132342", width=2)
                        self.canvas.create_oval(x1 + 2, y1 + 2, x2 - 2, y2 - 2, outline="#0B1526", width=1)

    def handle_motion(self, event):
            if self.game_over:
                return
            if not self.is_pvp and self.turn != PLAYER:
                return
    
            col = event.x // self.arena_cell_size
            if 0 <= col < COLUMN_COUNT and col != self.hover_col:
                self.hover_col = col
                self.draw_board()

    # ===========================================================
    # OWNER: Member 2 - game end check
    # ===========================================================
    def finish_if_needed(self, piece):
        pass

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