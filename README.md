# AI Agent

Small workspace demonstrating simple file utilities and an example `calculator` package used by tests.

## Project layout

- `main.py` — entry point for the agent demo
- `prompt.py` — prompt handling utilities
- `functions/` — helper functions used by the agent and tests
- `calculator/` — example package with its own `main.py` and tests
- `pyproject.toml` — project metadata
- `test_*.py` — root-level tests

## Setup

1. Create a virtual environment (optional but recommended):

   python -m venv .venv
   source .venv/bin/activate

2. Install dependencies according to `pyproject.toml` (example):

   # using pip (editable install)
   pip install -e .

   # or, if you use Poetry:
   poetry install

## Running

- Run the main demo:

  python main.py

- Run the calculator example:

  python calculator/main.py

## Tests

Run the test suite with `pytest`:

  pytest -q

## Contributing

Open an issue or submit a PR for improvements. Run tests locally before submitting.
