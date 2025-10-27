"""
Task storage and persistence functionality.
"""

import json
import os
from pathlib import Path
from typing import List, Optional

from .task import Task


class TaskStorage:
    """
    Handles task persistence using JSON file storage.

    Attributes:
        storage_path: Path to the JSON file storing tasks
    """

    def __init__(self, storage_path: Optional[str] = None):
        """
        Initialize TaskStorage.

        Args:
            storage_path: Custom path for storage file.
                         Defaults to ~/.taskmanager/tasks.json
        """
        if storage_path is None:
            home = Path.home()
            storage_dir = home / ".taskmanager"
            storage_dir.mkdir(exist_ok=True)
            self.storage_path = storage_dir / "tasks.json"
        else:
            self.storage_path = Path(storage_path)

        # Create file if it doesn't exist
        if not self.storage_path.exists():
            self._write_tasks([])

    def _read_tasks(self) -> List[dict]:
        """Read tasks from storage file."""
        try:
            with open(self.storage_path, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _write_tasks(self, tasks: List[dict]) -> None:
        """Write tasks to storage file."""
        with open(self.storage_path, "w") as f:
            json.dump(tasks, f, indent=2)

    def load_tasks(self) -> List[Task]:
        """
        Load all tasks from storage.

        Returns:
            List of Task objects
        """
        task_dicts = self._read_tasks()
        return [Task.from_dict(task_dict) for task_dict in task_dicts]

    def save_tasks(self, tasks: List[Task]) -> None:
        """
        Save all tasks to storage.

        Args:
            tasks: List of Task objects to save
        """
        task_dicts = [task.to_dict() for task in tasks]
        self._write_tasks(task_dicts)

    def add_task(self, task: Task) -> Task:
        """
        Add a new task to storage.

        Args:
            task: Task object to add

        Returns:
            The task with assigned task_id
        """
        tasks = self.load_tasks()

        # Assign new task ID
        if tasks:
            max_id = max(t.task_id for t in tasks if t.task_id is not None)
            task.task_id = max_id + 1
        else:
            task.task_id = 1

        tasks.append(task)
        self.save_tasks(tasks)
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a specific task by ID.

        Args:
            task_id: The task ID to retrieve

        Returns:
            Task object if found, None otherwise
        """
        tasks = self.load_tasks()
        for task in tasks:
            if task.task_id == task_id:
                return task
        return None

    def update_task(self, task: Task) -> bool:
        """
        Update an existing task.

        Args:
            task: Task object with updated data

        Returns:
            True if task was updated, False if not found
        """
        tasks = self.load_tasks()
        for i, t in enumerate(tasks):
            if t.task_id == task.task_id:
                tasks[i] = task
                self.save_tasks(tasks)
                return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id: The task ID to delete

        Returns:
            True if task was deleted, False if not found
        """
        tasks = self.load_tasks()
        initial_length = len(tasks)
        tasks = [t for t in tasks if t.task_id != task_id]

        if len(tasks) < initial_length:
            self.save_tasks(tasks)
            return True
        return False

    def clear_all(self) -> None:
        """Delete all tasks from storage."""
        self._write_tasks([])
