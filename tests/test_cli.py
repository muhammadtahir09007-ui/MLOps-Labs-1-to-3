"""Tests for the command line interface."""

import pytest
from click.testing import CliRunner
from PIL import Image

from cli.cli import cli


@pytest.fixture
def runner():
    return CliRunner()


@pytest.fixture
def image_path(tmp_path):
    path = tmp_path / "test.jpg"
    Image.new("RGB", (100, 100)).save(path)
    return str(path)


def test_predict_command(runner, image_path):
    result = runner.invoke(cli, ["predict", image_path])
    assert result.exit_code == 0
    assert result.output.strip() != ""


def test_resize_command(runner, image_path):
    result = runner.invoke(cli, ["resize", image_path, "50", "30"])
    assert result.exit_code == 0
    assert "50x30" in result.output
