import random
from config import AI_PIECE, PLAYER_PIECE
from board import get_valid_locations, get_next_open_row, drop_piece
from game_rules import winning_move, is_terminal_node
from evaluation import score_position


# ---------------------------------------------------------------
# OWNER: Member 4  (branch: feature/member4-ai)
# ---------------------------------------------------------------

def minimax_pruned(board, depth, alpha, beta, maximizingPlayer):
    valid_locations = get_valid_locations(board)
    is_terminal = is_terminal_node(board)

    if depth == 0 or is_terminal:
        if is_terminal:
            if winning_move(board, AI_PIECE):
                return None, 100000000000000
            if winning_move(board, PLAYER_PIECE):
                return None, -10000000000000
            return None, 0
        return None, score_position(board, AI_PIECE)

    if maximizingPlayer:
        value = float("-inf")
        column = random.choice(valid_locations)

        for col in valid_locations:
            row = get_next_open_row(board, col)
            b_copy = board.copy()
            drop_piece(b_copy, row, col, AI_PIECE)
            new_score = minimax_pruned(
                b_copy, depth - 1, alpha, beta, False
            )[1]

            if new_score > value:
                value, column = new_score, col

            alpha = max(alpha, value)
            if alpha >= beta:
                break

        return column, value

    value = float("inf")
    column = random.choice(valid_locations)

    for col in valid_locations:
        row = get_next_open_row(board, col)
        b_copy = board.copy()
        drop_piece(b_copy, row, col, PLAYER_PIECE)
        new_score = minimax_pruned(
            b_copy, depth - 1, alpha, beta, True
        )[1]

        if new_score < value:
            value, column = new_score, col

        beta = min(beta, value)
        if alpha >= beta:
            break

    return column, value


# ---------------------------------------------------------------
# OWNER: Member 1 - choose_ai_move()
# ---------------------------------------------------------------

def choose_ai_move(board, depth):
     col, _ = minimax_pruned(board, depth, float("-inf"), float("inf"), True)
     return col