# Running Tests

This page explains how to run the unit tests for the Python Tasker With Docs project.

## Prerequisites

Make sure you have pytest installed. If you haven't already, you can install it using:

```bash
uv add pytest --group dev
```

## Running the Tests

To run all tests, navigate to the project root directory and execute:

```bash
pytest
```

Or to run specifically the Task class tests:

```bash
pytest test_task.py
```

The tests cover:
- Task initialization with default values
- Task initialization with custom values
- Validation of status and priority enums
- Conversion of Task objects to dictionaries
