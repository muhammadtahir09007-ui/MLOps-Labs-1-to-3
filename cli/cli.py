"""Command line interface for the image classifier."""

import click
from PIL import Image

from mylib import logic


@click.group()
def cli():
    """Image classifier commands."""


@cli.command()
@click.argument("image_path")
def predict(image_path):
    """Predict the class of an image."""
    image = Image.open(image_path)
    label = logic.predict_class(image)
    click.echo(label)


@cli.command()
@click.argument("image_path")
@click.argument("width", type=int)
@click.argument("height", type=int)
def resize(image_path, width, height):
    """Resize an image to the given width and height."""
    image = Image.open(image_path)
    new_image = logic.resize_image(image, width, height)
    click.echo(f"{new_image.size[0]}x{new_image.size[1]}")


if __name__ == "__main__":
    cli()
