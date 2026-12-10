import numpy as np
from config import ROW_COUNT, COLUMN_COUNT, EMPTY

# ---------------------------------------------------------------
# OWNER: Member 1  
# ---------------------------------------------------------------

def create_board():
    return np.zeros((ROW_COUNT, COLUMN_COUNT), dtype=int)

def drop_piece(board, row, col, piece):
    board[row][col] = piece

def is_valid_location(board, col):
    if col < 0 or col >= COLUMN_COUNT:
        return False
    return board[ROW_COUNT - 1][col] == EMPTY

def get_next_open_row(board, col):
    for r in range(ROW_COUNT):
        if board[r][col] == EMPTY:
            return r
    return None

def get_valid_locations(board):
    return [col for col in range(COLUMN_COUNT) if is_valid_location(board, col)]

def print_board(board):
    print(np.flip(board, 0))
