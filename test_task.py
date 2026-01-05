import pytest
from datetime import datetime
from task import Task, TaskStatus, TaskPriority

@pytest.fixture
def sample_due_date():
    return datetime(2026, 1, 15)

def test_task_initialization_with_defaults():
    task = Task(name="Test Task", description="Test Description")
    assert isinstance(task.id, UUID)
    assert task.name == "Test Task"
    assert task.description == "Test Description"
    assert task.status == TaskStatus.PENDING
    assert task.priority == TaskPriority.MEDIUM
    assert task.due_date is None

def test_task_initialization_with_custom_values(sample_due_date):
    task = Task(
        name="Custom Task",
        description="Custom Description",
        status=TaskStatus.IN_PROGRESS,
        priority=TaskPriority.HIGH,
        due_date=sample_due_date
    )
    assert isinstance(task.id, UUID)
    assert task.name == "Custom Task"
    assert task.description == "Custom Description"
    assert task.status == TaskStatus.IN_PROGRESS
    assert task.priority == TaskPriority.HIGH
    assert task.due_date == sample_due_date

def test_invalid_status_raises_error():
    with pytest.raises(ValueError):
        Task(
            name="Invalid Status Task",
            description="Invalid Status Description",
            status="Invalid Status"  # This should be a TaskStatus enum
        )

def test_invalid_priority_raises_error():
    with pytest.raises(ValueError):
        Task(
            name="Invalid Priority Task",
            description="Invalid Priority Description",
            priority="Invalid Priority"  # This should be a TaskPriority enum
        )

def test_to_dict_returns_correct_structure(sample_due_date):
    task = Task(
        name="Dict Test Task",
        description="Dict Test Description",
        status=TaskStatus.COMPLETED,
        priority=TaskPriority.LOW,
        due_date=sample_due_date
    )
    task_dict = task.to_dict()
    assert task_dict["id"] == str(task.id)
    assert task_dict["name"] == "Dict Test Task"
    assert task_dict["description"] == "Dict Test Description"
    assert task_dict["status"] == "Completed"
    assert task_dict["priority"] == "Low"
    assert task_dict["due_date"] == sample_due_date.isoformat()
