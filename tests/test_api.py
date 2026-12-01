"""Tests for the REST API."""

import io

import pytest
from fastapi.testclient import TestClient
from PIL import Image

from api.api import app


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def image_bytes():
    buffer = io.BytesIO()
    Image.new("RGB", (100, 100)).save(buffer, format="JPEG")
    buffer.seek(0)
    return buffer


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "classifier" in response.text


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict(client, image_bytes):
    response = client.post(
        "/predict", files={"file": ("test.jpg", image_bytes, "image/jpeg")}
    )
    assert response.status_code == 200
    assert "label" in response.json()


def test_predict_invalid_file(client):
    bad = io.BytesIO(b"this is not an image")
    response = client.post("/predict", files={"file": ("bad.txt", bad, "text/plain")})
    assert response.status_code == 400


def test_resize(client, image_bytes):
    response = client.post(
        "/resize",
        files={"file": ("test.jpg", image_bytes, "image/jpeg")},
        data={"width": "50", "height": "30"},
    )
    assert response.status_code == 200
    assert response.json() == {"width": 50, "height": 30}


def test_resize_invalid_file(client):
    bad = io.BytesIO(b"this is not an image")
    response = client.post(
        "/resize",
        files={"file": ("bad.txt", bad, "text/plain")},
        data={"width": "50", "height": "30"},
    )
    assert response.status_code == 400
