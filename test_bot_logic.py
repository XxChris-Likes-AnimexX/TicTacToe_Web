from tic_tac_toe import get_bot_move

def test_bot_logic():
    # Test 1: Bot should win if it can
    board1 = ["O", "O", " ", "X", "X", " ", " ", " ", " "]
    move = get_bot_move(board1)
    assert move == 2, f"Bot should have picked index 2 to win, but picked {move}"
    
    # Test 2: Bot should block opponent if it cannot win itself
    board2 = ["X", "X", " ", "O", " ", " ", " ", " ", " "]
    move = get_bot_move(board2)
    assert move == 2, f"Bot should have picked index 2 to block X, but picked {move}"
    
    # Test 3: Bot takes center
    board3 = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
    move = get_bot_move(board3)
    assert move == 4, f"Bot should have picked center (4), but picked {move}"

    print("Bot logic tests passed!")

if __name__ == "__main__":
    test_bot_logic()
