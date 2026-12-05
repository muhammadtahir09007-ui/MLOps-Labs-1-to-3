"""Tests for the GUI."""

from unittest.mock import MagicMock, patch

from PIL import Image

from gui import app


@patch("gui.app.requests.post")
def test_predict_returns_label(mock_post):
    fake_response = MagicMock()
    fake_response.json.return_value = {"label": "cat"}
    mock_post.return_value = fake_response

    image = Image.new("RGB", (100, 100))
    result = app.predict(image)

    assert result == "cat"
