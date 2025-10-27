"""
Task model and related functionality.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional


class TaskPriority(Enum):
    """Task priority levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class TaskStatus(Enum):
    """Task status options."""
    PENDING = "pending"
    COMPLETED = "completed"


@dataclass
class Task:
    """
    Represents a single task.

    Attributes:
        title: The task title/description
        priority: Task priority level
        status: Current task status
        created_at: Timestamp when task was created
        completed_at: Timestamp when task was completed (if applicable)
        task_id: Unique identifier for the task
    """
    title: str
    priority: TaskPriority = TaskPriority.MEDIUM
    status: TaskStatus = TaskStatus.PENDING
    created_at: datetime = field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None
    task_id: Optional[int] = None

    def complete(self) -> None:
        """Mark the task as completed."""
        self.status = TaskStatus.COMPLETED
        self.completed_at = datetime.now()

    def is_completed(self) -> bool:
        """Check if the task is completed."""
        return self.status == TaskStatus.COMPLETED

    def to_dict(self) -> dict:
        """Convert task to dictionary for serialization."""
        return {
            "task_id": self.task_id,
            "title": self.title,
            "priority": self.priority.value,
            "status": self.status.value,
            "created_at": self.created_at.isoformat(),
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        """Create a Task instance from a dictionary."""
        return cls(
            task_id=data.get("task_id"),
            title=data["title"],
            priority=TaskPriority(data["priority"]),
            status=TaskStatus(data["status"]),
            created_at=datetime.fromisoformat(data["created_at"]),
            completed_at=datetime.fromisoformat(data["completed_at"])
                if data.get("completed_at") else None,
        )

    def __str__(self) -> str:
        """String representation of the task."""
        status_symbol = "✓" if self.is_completed() else "○"
        priority_str = f"[{self.priority.value.upper()}]"
        return f"{status_symbol} {priority_str} {self.title}"
