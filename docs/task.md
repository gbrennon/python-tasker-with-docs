# Task Class

The `Task` class represents a task in the task management system.

## Attributes

### id
- **Type**: `UUID`
- **Description**: Unique identifier for the task, automatically generated when a task is created.

### name
- **Type**: `str`
- **Description**: Name of the task.

### description
- **Type**: `str`
- **Description**: Detailed description of the task.

### status
- **Type**: `TaskStatus` enum
- **Allowed Values**: 
  - `Pending`
  - `InProgress` 
  - `Completed`
- **Description**: Current status of the task.

### priority
- **Type**: `TaskPriority` enum
- **Allowed Values**: 
  - `Low`
  - `Medium`
  - `High`
- **Description**: Priority level of the task.

### due_date
- **Type**: `datetime` or `None`
- **Description**: Due date for the task. Can be `None` if no due date is set.

## Example Usage

```python
from datetime import datetime
from task import Task, TaskStatus, TaskPriority

# Create a new task
task = Task(
    name="Implement authentication",
    description="Add user authentication to the application",
    status=TaskStatus.IN_PROGRESS,
    priority=TaskPriority.HIGH,
    due_date=datetime(2026, 1, 15)
)

print(task)
