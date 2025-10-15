from flask import Flask, render_template, request, jsonify
from game_logic import check_state, state_coords

app = Flask(__name__)

guessed_states = set()

@app.route('/')
def index():
    state_names = sorted([name.title() for name in state_coords.keys()])
    return render_template('index.html', state_names=state_names)

@app.route('/guess', methods=['POST'])
def guess():
    data = request.get_json()
    state = data.get('state', '')
    result = check_state(state)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
