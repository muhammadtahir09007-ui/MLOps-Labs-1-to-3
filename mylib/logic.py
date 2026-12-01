"""Logic of the image classifier."""

import random

CLASS_NAMES = ["cat", "dog", "rabbit", "bird"]


def predict_class(image):
    """Return a class label for the image (random for now)."""
    width, height = image.size
    random.seed(width * height)
    return random.choice(CLASS_NAMES)


def resize_image(image, width, height):
    """Resize the image to the given width and height."""
    return image.resize((width, height))


def to_grayscale(image):
    """Convert the image to grayscale."""
    return image.convert("L")
