"""
Tests for the TaskStorage class.
"""

import pytest
import tempfile
import os
from pathlib import Path

from taskmanager.task import Task, TaskPriority
from taskmanager.storage import TaskStorage


class TestTaskStorage:
    """Test cases for TaskStorage class."""

    @pytest.fixture
    def temp_storage(self):
        """Create a temporary storage file for testing."""
        temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json')
        temp_file.close()
        storage = TaskStorage(storage_path=temp_file.name)
        yield storage
        # Cleanup
        if os.path.exists(temp_file.name):
            os.unlink(temp_file.name)

    def test_storage_initialization(self, temp_storage):
        """Test storage initialization creates file."""
        assert temp_storage.storage_path.exists()

    def test_add_task(self, temp_storage):
        """Test adding a task to storage."""
        task = Task(title="Test task", priority=TaskPriority.HIGH)
        saved_task = temp_storage.add_task(task)

        assert saved_task.task_id == 1
        assert saved_task.title == "Test task"

    def test_add_multiple_tasks(self, temp_storage):
        """Test adding multiple tasks assigns unique IDs."""
        task1 = Task(title="Task 1")
        task2 = Task(title="Task 2")

        saved_task1 = temp_storage.add_task(task1)
        saved_task2 = temp_storage.add_task(task2)

        assert saved_task1.task_id == 1
        assert saved_task2.task_id == 2

    def test_load_tasks(self, temp_storage):
        """Test loading tasks from storage."""
        task1 = Task(title="Task 1")
        task2 = Task(title="Task 2")

        temp_storage.add_task(task1)
        temp_storage.add_task(task2)

        tasks = temp_storage.load_tasks()

        assert len(tasks) == 2
        assert tasks[0].title == "Task 1"
        assert tasks[1].title == "Task 2"

    def test_get_task(self, temp_storage):
        """Test retrieving a specific task."""
        task = Task(title="Test task")
        saved_task = temp_storage.add_task(task)

        retrieved_task = temp_storage.get_task(saved_task.task_id)

        assert retrieved_task is not None
        assert retrieved_task.task_id == saved_task.task_id
        assert retrieved_task.title == "Test task"

    def test_get_nonexistent_task(self, temp_storage):
        """Test retrieving a task that doesn't exist."""
        task = temp_storage.get_task(999)
        assert task is None

    def test_update_task(self, temp_storage):
        """Test updating an existing task."""
        task = Task(title="Original title")
        saved_task = temp_storage.add_task(task)

        saved_task.title = "Updated title"
        saved_task.complete()
        result = temp_storage.update_task(saved_task)

        assert result is True

        updated_task = temp_storage.get_task(saved_task.task_id)
        assert updated_task.title == "Updated title"
        assert updated_task.is_completed()

    def test_update_nonexistent_task(self, temp_storage):
        """Test updating a task that doesn't exist."""
        task = Task(title="Test", task_id=999)
        result = temp_storage.update_task(task)

        assert result is False

    def test_delete_task(self, temp_storage):
        """Test deleting a task."""
        task = Task(title="Test task")
        saved_task = temp_storage.add_task(task)

        result = temp_storage.delete_task(saved_task.task_id)

        assert result is True
        assert temp_storage.get_task(saved_task.task_id) is None

    def test_delete_nonexistent_task(self, temp_storage):
        """Test deleting a task that doesn't exist."""
        result = temp_storage.delete_task(999)
        assert result is False

    def test_clear_all(self, temp_storage):
        """Test clearing all tasks."""
        temp_storage.add_task(Task(title="Task 1"))
        temp_storage.add_task(Task(title="Task 2"))
        temp_storage.add_task(Task(title="Task 3"))

        temp_storage.clear_all()

        tasks = temp_storage.load_tasks()
        assert len(tasks) == 0

    def test_persistence(self, temp_storage):
        """Test that tasks persist across storage instances."""
        task = Task(title="Persistent task")
        temp_storage.add_task(task)

        # Create new storage instance with same file
        new_storage = TaskStorage(storage_path=str(temp_storage.storage_path))
        tasks = new_storage.load_tasks()

        assert len(tasks) == 1
        assert tasks[0].title == "Persistent task"
