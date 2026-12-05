SRC := mylib api cli

install:
	uv sync --locked

format:
	uv run black .

format-check:
	uv run black --check .

lint:
	uv run pylint --disable=R,C $(SRC)

test:
	uv run pytest tests -v --cov=mylib --cov=api --cov=cli --cov-fail-under=90

refactor: format lint

all: install format-check lint test

run-api:
	uv run uvicorn api.api:app --reload

run-gui:
	uv run python -m gui.app

docker-build:
	docker build -t image-classifier .

docker-run:
	docker run --rm -p 8000:8000 image-classifier
