from flask import Flask, render_template, jsonify, request
from game_logic import check_winner, get_bot_move

app = Flask(__name__)

# Simple game state
game_state = {
    "board": [" "] * 9,
    "current_player": "X",
    "winner": None,
    "mode": "pvp"  # "pvp" for Player vs Player, "pvb" for Player vs Bot
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/status', methods=['GET'])
def get_status():
    return jsonify(game_state)

@app.route('/api/move', methods=['POST'])
def make_move():
    global game_state
    data = request.json
    move = data.get('move')

    if move is None or move < 0 or move > 8 or game_state["board"][move] != " ":
        return jsonify({"error": "Invalid move"}), 400

    # Apply move
    game_state["board"][move] = game_state["current_player"]

    # Check winner
    game_state["winner"] = check_winner(game_state["board"])

    # Switch player
    if game_state["winner"] is None:
        game_state["current_player"] = "O" if game_state["current_player"] == "X" else "X"

        # If it's Bot's turn and mode is Player vs Bot
        if game_state["current_player"] == "O" and game_state["mode"] == "pvb":
            bot_move = get_bot_move(game_state["board"])
            game_state["board"][bot_move] = "O"
            game_state["winner"] = check_winner(game_state["board"])
            if game_state["winner"] is None:
                game_state["current_player"] = "X"

    return jsonify(game_state)



@app.route('/api/reset', methods=['POST'])
def reset():
    global game_state
    data = request.json
    mode = data.get('mode', 'pvp')
    
    game_state = {
        "board": [" "] * 9,
        "current_player": "X",
        "winner": None,
        "mode": mode
    }
    return jsonify(game_state)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
