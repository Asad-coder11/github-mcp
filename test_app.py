# test_app.py – pytest suite for the minimal Flask Snake app

import pytest
from app import app

@pytest.fixture
def client():
    # Flask provides a test client for making requests to the application.
    with app.test_client() as client:
        yield client

def test_root_status_code(client):
    """The root endpoint should return HTTP 200 OK."""
    response = client.get('/')
    assert response.status_code == 200

def test_root_content_type_html(client):
    """The response should be HTML content."""
    response = client.get('/')
    # Flask may return content type with charset, e.g., 'text/html; charset=utf-8'
    assert response.headers["Content-Type"].startswith("text/html")

def test_root_contains_canvas(client):
    """The served HTML should contain the game canvas element."""
    response = client.get('/')
    data = response.get_data(as_text=True)
    assert '<canvas id="c"' in data
    # Also check that the JavaScript code that draws the snake is present.
    assert 'c=document.getElementById' in data

def test_static_file_exists():
    """The static game.html file should exist on disk and be readable."""
    import os
    path = os.path.join('static', 'game.html')
    assert os.path.isfile(path), f"{path} does not exist"
    # Ensure the file is not empty and contains expected markers.
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    assert '<!DOCTYPE html>' in content
    assert 'Snake' in content
    assert '<canvas' in content
