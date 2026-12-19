import os
import random

def print_board(board):
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("-----------")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("-----------")
    print(f" {board[6]} | {board[7]} | {board[8]} ")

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

def play_game():
    board = [" "] * 9
    print("Welcome to Tic-Tac-Toe!")
    print("Positions are 1-9, starting from top-left.")
    
    mode = input("Choose mode: (1) Player vs Player (2) Player vs Bot: ")
    
    current_player = "X"
    
    while True:
        print_board(board)
        
        winner = check_winner(board)
        if winner:
            if winner == "Draw":
                print("It's a draw!")
            else:
                print(f"Player {winner} wins!")
            break

        if current_player == "X":
            print("Player X's turn.")
            try:
                move = int(input("Enter position (1-9): ")) - 1
                if move < 0 or move > 8 or board[move] != " ":
                    print("Invalid move! Try again.")
                    continue
                board[move] = "X"
            except ValueError:
                print("Please enter a number between 1 and 9.")
                continue
        else:
            if mode == "2":
                print("Bot (O) is thinking...")
                move = get_bot_move(board)
                board[move] = "O"
                print(f"Bot chose position {move + 1}")
            else:
                print("Player O's turn.")
                try:
                    move = int(input("Enter position (1-9): ")) - 1
                    if move < 0 or move > 8 or board[move] != " ":
                        print("Invalid move! Try again.")
                        continue
                    board[move] = "O"
                except ValueError:
                    print("Please enter a number between 1 and 9.")
                    continue
        
        current_player = "O" if current_player == "X" else "X"

if __name__ == "__main__":
    play_game()
