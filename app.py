# app.py – minimal Flask server
from flask import Flask, send_from_directory

app = Flask(__name__, static_folder='static')

@app.route('/')
def index():
    # Serve the single HTML game file
    return send_from_directory(app.static_folder, 'game.html')

if __name__ == '__main__':
    # Debug mode is fine for a demo; change to False for production
    app.run(debug=True)
