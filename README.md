# MLOps Labs 1 to 3

![CI](https://github.com/muhammadtahir09007-ui/MLOps-Labs-1-to-3/actions/workflows/CI.yml/badge.svg)

This repository contains the labs of the MLOps subject. The project is a simple image classifier that grows during the labs. In Lab 1 the prediction is random; in later labs it will use a real deep learning model.

## What it does

- Predict the class of an image (random in Lab 1)
- Resize an image
- Convert an image to grayscale

The same logic is used from three interfaces:

- mylib/ : the logic (functions)
- cli/ : a command line interface (click)
- api/ : a REST API (FastAPI) with a home page, /health and /predict

## How to use it

- Install dependencies: `make install`
- Check format: `make format-check`
- Lint: `make lint`
- Run tests: `make test`
- Run the API: `uv run python -m api.api`
- Use the CLI: `uv run python -m cli.cli predict image.jpg`
