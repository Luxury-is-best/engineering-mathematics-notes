# AGENTS.md

## Cursor Cloud specific instructions

### Project Overview

This is a Python project (`engineering-mathematics-notes`) managed with `uv`. The project uses Python 3.12+.

### Development Commands

| Task | Command |
|------|---------|
| Run application | `uv run python main.py` |
| Lint (ruff check) | `uv run ruff check .` |
| Format check | `uv run ruff format --check .` |
| Format fix | `uv run ruff format .` |
| Run tests | `uv run pytest -v` |
| Add dependency | `uv add <package>` |
| Add dev dependency | `uv add --dev <package>` |
| Sync dependencies | `uv sync` |

### Notes

- `uv` is installed at `~/.local/bin/uv`. The PATH is already configured in `~/.bashrc`.
- The virtual environment is located at `.venv/` in the project root and is managed automatically by `uv`.
- Ruff is configured in `pyproject.toml` with line-length=88, targeting Python 3.12.
- Tests live in the `tests/` directory; pytest is configured via `pyproject.toml`.
