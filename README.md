# Tasks

App mínima de tareas en Python para practicar los labs de GH-600. Las tareas se
guardan en memoria: se pierden al terminar el proceso.

## Requisitos

- Python 3.12 o superior
- [uv](https://docs.astral.sh/uv/)

## Preparación

Desde la raíz del proyecto:

```powershell
uv sync
```

## Uso

Iniciá una sesión de Python con `uv run python` y probá:

```python
from tasks.core import add_task, complete_task, list_tasks

tarea = add_task("Preparar el lab")
print(list_tasks(status="pending"))
complete_task(tarea.id)
print(list_tasks(status="completed"))
```

Cada tarea tiene un ID, un título y un estado (`pending` o `completed`).
`list_tasks()` devuelve todas las tareas; `list_tasks(status=...)` filtra por
estado. `complete_task` lanza `ValueError` si el ID no existe.

## Validación

```powershell
uv run pytest
uv run ruff check .
```

El comando `uv run tasks` solo muestra un saludo: la gestión de tareas se usa
por ahora desde Python, no desde una interfaz de línea de comandos.