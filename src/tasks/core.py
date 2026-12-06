from dataclasses import dataclass
from typing import Literal

Priority = Literal["low", "medium", "high"]


@dataclass
class Task:
    id: int
    title: str
    status: str = "pending"
    priority: Priority = "medium"

    def __post_init__(self) -> None:
        if self.priority not in ("low", "medium", "high"):
            raise ValueError(f"Invalid priority: {self.priority}")


_tasks: list[Task] = []
_next_id = 1


def add_task(title: str, priority: Priority = "medium") -> Task:
    global _next_id
    task = Task(id=_next_id, title=title, priority=priority)
    _tasks.append(task)
    _next_id += 1
    return task


def complete_task(task_id: int) -> Task:
    for task in _tasks:
        if task.id == task_id:
            task.status = "completed"
            return task
    raise ValueError(f"No task found with id {task_id}")


def list_tasks(
    status: str | None = None, priority: Priority | None = None
) -> list[Task]:
    return [
        task
        for task in _tasks
        if (status is None or task.status == status)
        and (priority is None or task.priority == priority)
    ]
