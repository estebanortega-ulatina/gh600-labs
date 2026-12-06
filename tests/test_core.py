import pytest

from tasks import core


@pytest.fixture(autouse=True)
def reset_tasks(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(core, "_tasks", [])
    monkeypatch.setattr(core, "_next_id", 1)


def test_add_task_assigns_id_and_pending_status() -> None:
    task = core.add_task("Read the docs")

    assert (task.id, task.title, task.status) == (1, "Read the docs", "pending")


def test_complete_task_marks_task_completed() -> None:
    task = core.add_task("Read the docs")

    completed = core.complete_task(task.id)

    assert completed.status == "completed"


def test_list_tasks_filters_by_status() -> None:
    pending = core.add_task("Read the docs")
    core.add_task("Run the tests")
    core.complete_task(2)

    assert core.list_tasks(status="pending") == [pending]
    assert [task.title for task in core.list_tasks(status="completed")] == [
        "Run the tests"
    ]


def test_complete_unknown_task_raises_value_error() -> None:
    with pytest.raises(ValueError, match="No task found with id 42"):
        core.complete_task(42)
