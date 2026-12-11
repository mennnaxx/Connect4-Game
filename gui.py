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