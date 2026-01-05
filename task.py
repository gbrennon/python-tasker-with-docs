from uuid import UUID, uuid4
from datetime import datetime
from enum import Enum

class TaskStatus(Enum):
    PENDING = "Pending"
    IN_PROGRESS = "InProgress" 
    COMPLETED = "Completed"

class TaskPriority(Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

class Task:
    def __init__(
        self,
        name: str,
        description: str,
        status: TaskStatus = TaskStatus.PENDING,
        priority: TaskPriority = TaskPriority.MEDIUM,
        due_date: datetime | None = None
    ):
        self.id = uuid4()
        self.name = name
        self.description = description
        self.status = status
        self.priority = priority
        self.due_date = due_date

    def __str__(self):
        return f"Task(id={self.id}, name='{self.name}', status={self.status.value})"

    def to_dict(self):
        return {
            "id": str(self.id),
            "name": self.name,
            "description": self.description,
            "status": self.status.value,
            "priority": self.priority.value,
            "due_date": self.due_date.isoformat() if self.due_date else None
        }
