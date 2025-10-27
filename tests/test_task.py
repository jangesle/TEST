"""
Tests for the Task model.
"""

import pytest
from datetime import datetime

from taskmanager.task import Task, TaskPriority, TaskStatus


class TestTask:
    """Test cases for Task class."""

    def test_task_creation_default(self):
        """Test creating a task with default values."""
        task = Task(title="Test task")

        assert task.title == "Test task"
        assert task.priority == TaskPriority.MEDIUM
        assert task.status == TaskStatus.PENDING
        assert task.completed_at is None
        assert isinstance(task.created_at, datetime)

    def test_task_creation_with_priority(self):
        """Test creating a task with specific priority."""
        task = Task(title="Important task", priority=TaskPriority.HIGH)

        assert task.title == "Important task"
        assert task.priority == TaskPriority.HIGH

    def test_task_complete(self):
        """Test completing a task."""
        task = Task(title="Test task")
        assert not task.is_completed()

        task.complete()

        assert task.is_completed()
        assert task.status == TaskStatus.COMPLETED
        assert task.completed_at is not None
        assert isinstance(task.completed_at, datetime)

    def test_task_to_dict(self):
        """Test converting task to dictionary."""
        task = Task(
            title="Test task",
            priority=TaskPriority.HIGH,
            task_id=1
        )

        task_dict = task.to_dict()

        assert task_dict["task_id"] == 1
        assert task_dict["title"] == "Test task"
        assert task_dict["priority"] == "high"
        assert task_dict["status"] == "pending"
        assert "created_at" in task_dict
        assert task_dict["completed_at"] is None

    def test_task_from_dict(self):
        """Test creating task from dictionary."""
        task_dict = {
            "task_id": 1,
            "title": "Test task",
            "priority": "high",
            "status": "pending",
            "created_at": datetime.now().isoformat(),
            "completed_at": None
        }

        task = Task.from_dict(task_dict)

        assert task.task_id == 1
        assert task.title == "Test task"
        assert task.priority == TaskPriority.HIGH
        assert task.status == TaskStatus.PENDING

    def test_task_string_representation(self):
        """Test string representation of task."""
        task = Task(title="Test task", priority=TaskPriority.HIGH)
        task_str = str(task)

        assert "Test task" in task_str
        assert "HIGH" in task_str
        assert "○" in task_str  # Pending symbol

        task.complete()
        task_str = str(task)

        assert "✓" in task_str  # Completed symbol

    def test_task_completed_to_dict(self):
        """Test converting completed task to dictionary."""
        task = Task(title="Test task", task_id=1)
        task.complete()

        task_dict = task.to_dict()

        assert task_dict["status"] == "completed"
        assert task_dict["completed_at"] is not None
