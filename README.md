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

tarea = add_task("Preparar el lab", priority="high")
print(list_tasks(status="pending"))
print(list_tasks(priority="high"))
complete_task(tarea.id)
print(list_tasks(status="completed"))
```

Cada tarea tiene un ID, un título, un estado (`pending` o `completed`) y una
prioridad (`low`, `medium` o `high`, por defecto `medium`). Una prioridad
inválida lanza `ValueError`. `list_tasks()` devuelve todas las tareas;
`list_tasks(status=..., priority=...)` filtra por estado y/o prioridad.
`complete_task` lanza `ValueError` si el ID no existe.

## Validación

```powershell
uv run pytest
uv run ruff check .
```

El comando `uv run tasks` solo muestra un saludo: la gestión de tareas se usa
por ahora desde Python, no desde una interfaz de línea de comandos.