import random

def check_winner(board):
    winning_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
        (0, 4, 8), (2, 4, 6)               # Diagonals
    ]
    for combo in winning_combinations:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] and board[combo[0]] != " ":
            return board[combo[0]]
    if " " not in board:
        return "Draw"
    return None

def get_bot_move(board):
    winning_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    
    # 1. Can I win in one move?
    for combo in winning_combinations:
        marks = [board[i] for i in combo]
        if marks.count("O") == 2 and marks.count(" ") == 1:
            for i in combo:
                if board[i] == " ":
                    return i
    
    # 2. Do I need to block the opponent?
    for combo in winning_combinations:
        marks = [board[i] for i in combo]
        if marks.count("X") == 2 and marks.count(" ") == 1:
            for i in combo:
                if board[i] == " ":
                    return i
    
    # 3. Take center
    if board[4] == " ":
        return 4
    
    # 4. Take a random empty spot
    empty_indices = [i for i, val in enumerate(board) if val == " "]
    return random.choice(empty_indices)
