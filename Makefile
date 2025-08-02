.PHONY: help deps dev test lint format docker-build docker-run clean

SERVICE_NAME := pyairtable-ai

help:
	@echo "Available commands:"
	@echo "  make deps        Install dependencies"
	@echo "  make dev         Run in development mode"
	@echo "  make test        Run tests"
	@echo "  make lint        Run linting"
	@echo "  make format      Format code"
	@echo "  make docker-*    Docker commands"

deps:
	pip install -r requirements.txt
	pip install pytest pytest-asyncio pytest-cov black isort flake8

dev:
	uvicorn src.main:app --reload --host 0.0.0.0 --port 8091

test:
	pytest -v --cov=src tests/

lint:
	flake8 src/ tests/ --max-line-length=88 --extend-ignore=E203,W503

format:
	black src/ tests/
	isort src/ tests/

docker-build:
	docker build -t $(SERVICE_NAME) .

docker-run:
	docker run -p 8091:8091 --env-file .env $(SERVICE_NAME)

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .coverage htmlcov .pytest_cache
