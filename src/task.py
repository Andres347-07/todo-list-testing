from enum import Enum, auto

class Priority(Enum):
    LOW = auto()
    MEDIUM = auto()
    HIGH = auto()

class Status(Enum):
    PENDING = auto()
    IN_PROGRESS = auto()
    COMPLETED = auto()

class Task:
    def __init__(self, id: int, title: str, priority: Priority = Priority.MEDIUM, status: Status = Status.PENDING):
        if not title or not isinstance(title, str):
            raise ValueError("El título de la tarea debe ser una cadena no vacía.")
        self.id = id
        self.title = title
        self.priority = priority
        self.status = status

    def update_status(self, new_status: Status):
        if not isinstance(new_status, Status):
            raise ValueError("Estado inválido.")
        self.status = new_status

    def __repr__(self):
        return f"<Task {self.id}: {self.title} [{self.status.name}]>"
