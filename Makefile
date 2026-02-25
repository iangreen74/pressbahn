.PHONY: install test lint lint-fix typecheck run

install:
	pip install -e ".[dev]"

test:
	python3 -m pytest tests/ -v

lint:
	ruff check pressbahn/ tests/
	ruff format --check pressbahn/ tests/

lint-fix:
	ruff check --fix pressbahn/ tests/
	ruff format pressbahn/ tests/

typecheck:
	mypy pressbahn/

run:
	python3 -m pressbahn
