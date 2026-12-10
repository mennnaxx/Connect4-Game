import random
from config import AI_PIECE, PLAYER_PIECE
from board import get_valid_locations, get_next_open_row, drop_piece
from game_rules import winning_move, is_terminal_node
from evaluation import score_position


# ---------------------------------------------------------------
# OWNER: Member 4  (branch: feature/member4-ai)
# ---------------------------------------------------------------

def minimax_pruned(board, depth, alpha, beta, maximizingPlayer):
    pass


# ---------------------------------------------------------------
# OWNER: Member 1 - choose_ai_move()
# ---------------------------------------------------------------

def choose_ai_move(board, depth):
     col, _ = minimax_pruned(board, depth, float("-inf"), float("inf"), True)
     return col