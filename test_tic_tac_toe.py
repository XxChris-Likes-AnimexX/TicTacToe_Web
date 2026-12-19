from tic_tac_toe import check_winner

def test_logic():
    # Test Row Win
    assert check_winner(["X", "X", "X", " ", " ", " ", " ", " ", " "]) == "X"
    # Test Column Win
    assert check_winner(["X", " ", " ", "X", " ", " ", "X", " ", " "]) == "X"
    # Test Diagonal Win
    assert check_winner(["O", " ", " ", " ", "O", " ", " ", " ", "O"]) == "O"
    # Test Draw
    assert check_winner(["X", "O", "X", "X", "O", "O", "O", "X", "X"]) == "Draw"
    # Test No Win
    assert check_winner(["X", "O", "X", " ", "O", " ", " ", " ", " "]) is None
    
    print("All logic tests passed!")

if __name__ == "__main__":
    test_logic()
