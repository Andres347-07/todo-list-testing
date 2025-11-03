import pytest
from src.task import Task, Priority, Status

def test_create_valid_task():
    task = Task(1, "Estudiar Testing", Priority.HIGH)
    assert task.title == "Estudiar Testing"
    assert task.status == Status.PENDING

def test_create_invalid_task():
    with pytest.raises(ValueError):
        Task(2, "")

def test_update_status_valid():
    task = Task(3, "Practicar Python")
    task.update_status(Status.COMPLETED)
    assert task.status == Status.COMPLETED

def test_update_status_invalid():
    task = Task(4, "Leer Clean Code")
    with pytest.raises(ValueError):
        task.update_status("DONE")
