# AGENTS.md
- Python 3.12 con uv. Instalar: `uv sync`. Tests: `uv run pytest -q`. Lint: `uv run ruff check .`.
- Código en `src/tasks/`, tests en `tests/`.
- Todo cambio de comportamiento lleva test (pytest, funciones, no clases).
- Sin dependencias nuevas salvo que se justifiquen en el PR. Un issue, un PR.
