from dataclasses import dataclass


@dataclass
class Task:
    id: int
    title: str
    status: str = "pending"


_tasks: list[Task] = []
_next_id = 1


def add_task(title: str) -> Task:
    global _next_id
    task = Task(id=_next_id, title=title)
    _tasks.append(task)
    _next_id += 1
    return task


def complete_task(task_id: int) -> Task:
    for task in _tasks:
        if task.id == task_id:
            task.status = "completed"
            return task
    raise ValueError(f"No task found with id {task_id}")


def list_tasks(status: str | None = None) -> list[Task]:
    if status is None:
        return list(_tasks)
    return [task for task in _tasks if task.status == status]
