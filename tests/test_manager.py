import pytest
from src.task import Task, Priority, Status
from src.task_manager import TaskManager

@pytest.fixture
def manager():
    return TaskManager()

def test_add_task(manager):
    task = Task(1, "Diseñar arquitectura", Priority.MEDIUM)
    manager.add_task(task)
    assert len(manager.tasks) == 1

def test_add_duplicate_task(manager):
    t1 = Task(1, "Revisar código")
    manager.add_task(t1)
    with pytest.raises(ValueError):
        manager.add_task(Task(1, "Duplicada"))

def test_update_task_status(manager):
    t1 = Task(1, "Implementar CI/CD")
    manager.add_task(t1)
    manager.update_task(1, Status.COMPLETED)
    assert t1.status == Status.COMPLETED

def test_get_by_status(manager):
    t1 = Task(1, "Prueba 1", status=Status.PENDING)
    t2 = Task(2, "Prueba 2", status=Status.COMPLETED)
    manager.add_task(t1)
    manager.add_task(t2)
    pending = manager.get_by_status(Status.PENDING)
    assert len(pending) == 1 and pending[0].id == 1
