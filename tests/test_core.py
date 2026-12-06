import pytest

from tasks import core


@pytest.fixture(autouse=True)
def reset_tasks(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(core, "_tasks", [])
    monkeypatch.setattr(core, "_next_id", 1)


def test_add_task_assigns_id_and_pending_status() -> None:
    task = core.add_task("Read the docs")

    assert (task.id, task.title, task.status) == (1, "Read the docs", "pending")


def test_add_task_defaults_to_medium_priority() -> None:
    assert core.add_task("Read the docs").priority == "medium"


@pytest.mark.parametrize("priority", ["low", "medium", "high"])
def test_add_task_accepts_priority(priority: core.Priority) -> None:
    assert core.add_task("Read the docs", priority=priority).priority == priority


def test_add_task_rejects_invalid_priority() -> None:
    with pytest.raises(ValueError, match="Invalid priority"):
        core.add_task("Read the docs", priority="urgent")

    assert core.list_tasks() == []
    assert core.add_task("Run the tests").id == 1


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


def test_list_tasks_filters_by_priority() -> None:
    core.add_task("Low", priority="low")
    high = core.add_task("High", priority="high")
    core.add_task("Default")

    assert core.list_tasks(priority="high") == [high]


def test_list_tasks_combines_status_and_priority_filters() -> None:
    pending = core.add_task("Pending high", priority="high")
    completed = core.add_task("Completed high", priority="high")
    core.add_task("Pending low", priority="low")
    core.complete_task(completed.id)

    assert core.list_tasks(status="pending", priority="high") == [pending]


def test_complete_unknown_task_raises_value_error() -> None:
    with pytest.raises(ValueError, match="No task found with id 42"):
        core.complete_task(42)
