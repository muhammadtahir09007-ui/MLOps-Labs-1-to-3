"""Tests for the logic module."""

from PIL import Image

from mylib import logic


def test_predict_class_returns_known_label():
    image = Image.new("RGB", (100, 100))
    label = logic.predict_class(image)
    assert label in logic.CLASS_NAMES


def test_resize_image_changes_size():
    image = Image.new("RGB", (100, 100))
    new_image = logic.resize_image(image, 50, 30)
    assert new_image.size == (50, 30)


def test_to_grayscale_changes_mode():
    image = Image.new("RGB", (100, 100))
    gray = logic.to_grayscale(image)
    assert gray.mode == "L"
