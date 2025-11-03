from typing import List
from .task import Task, Status

class TaskManager:
    def __init__(self):
        self.tasks: List[Task] = []

    def add_task(self, task: Task):
        if any(t.id == task.id for t in self.tasks):
            raise ValueError(f"Ya existe una tarea con ID {task.id}")
        self.tasks.append(task)

    def update_task(self, task_id: int, new_status: Status):
        task = self._find_task(task_id)
        task.update_status(new_status)

    def get_by_status(self, status: Status) -> List[Task]:
        return [t for t in self.tasks if t.status == status]

    def _find_task(self, task_id: int) -> Task:
        for t in self.tasks:
            if t.id == task_id:
                return t
        raise ValueError(f"No se encontró la tarea con ID {task_id}")
