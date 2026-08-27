# Snake Demo – Minimal Python + HTML/JS Prototype

## Overview
A tiny Flask server serves a **single** HTML file that implements the classic Snake game using only native HTML, CSS, and JavaScript (≤ 60 lines).

## Prerequisites
- Python 3.8+
- `pip install flask`

## Running the Demo
```bash
# Clone the repo (or copy files into a directory)
# cd into the project folder
pip install flask  # install dependency
python app.py       # start the Flask server
```
Open a browser and go to `http://127.0.0.1:5000/`. Use the arrow keys to play.

## Project Structure
```
project/
├─ app.py          # Flask entry point
├─ static/
│  └─ game.html    # 60‑line self‑contained game
└─ README.md
```

No database, no extra static assets, no external JS libraries. Everything needed for the demo lives in these two files.
