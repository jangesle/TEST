"""
Command-line interface for Task Manager.
"""

import click
from typing import Optional

from .task import Task, TaskPriority, TaskStatus
from .storage import TaskStorage


@click.group()
@click.version_option(version="0.1.0")
def cli():
    """Task Manager CLI - Manage your tasks from the command line."""
    pass


@cli.command()
@click.argument("title")
@click.option(
    "--priority", "-p",
    type=click.Choice(["low", "medium", "high"], case_sensitive=False),
    default="medium",
    help="Task priority level"
)
def add(title: str, priority: str):
    """Add a new task."""
    storage = TaskStorage()
    task = Task(
        title=title,
        priority=TaskPriority(priority.lower())
    )
    task = storage.add_task(task)

    click.echo(click.style("✓ Task added successfully!", fg="green"))
    click.echo(f"  ID: {task.task_id}")
    click.echo(f"  Title: {task.title}")
    click.echo(f"  Priority: {task.priority.value}")


@cli.command()
@click.option(
    "--status", "-s",
    type=click.Choice(["all", "pending", "completed"], case_sensitive=False),
    default="all",
    help="Filter tasks by status"
)
@click.option(
    "--priority", "-p",
    type=click.Choice(["low", "medium", "high"], case_sensitive=False),
    help="Filter tasks by priority"
)
def list(status: str, priority: Optional[str]):
    """List all tasks."""
    storage = TaskStorage()
    tasks = storage.load_tasks()

    # Apply filters
    if status != "all":
        tasks = [t for t in tasks if t.status.value == status]

    if priority:
        tasks = [t for t in tasks if t.priority.value == priority.lower()]

    if not tasks:
        click.echo(click.style("No tasks found.", fg="yellow"))
        return

    click.echo(click.style("\nYour Tasks:", fg="blue", bold=True))
    click.echo("-" * 60)

    for task in tasks:
        status_color = "green" if task.is_completed() else "white"
        priority_color = {
            "high": "red",
            "medium": "yellow",
            "low": "blue"
        }.get(task.priority.value, "white")

        status_symbol = "✓" if task.is_completed() else "○"

        click.echo(
            f"{click.style(str(task.task_id), fg='cyan')} "
            f"{click.style(status_symbol, fg=status_color)} "
            f"{click.style('[' + task.priority.value.upper() + ']', fg=priority_color)} "
            f"{task.title}"
        )

    click.echo("-" * 60)
    click.echo(f"Total: {len(tasks)} task(s)")


@cli.command()
@click.argument("task_id", type=int)
def complete(task_id: int):
    """Mark a task as completed."""
    storage = TaskStorage()
    task = storage.get_task(task_id)

    if not task:
        click.echo(click.style(f"✗ Task {task_id} not found.", fg="red"))
        return

    if task.is_completed():
        click.echo(click.style(f"Task {task_id} is already completed.", fg="yellow"))
        return

    task.complete()
    storage.update_task(task)

    click.echo(click.style(f"✓ Task {task_id} marked as completed!", fg="green"))
    click.echo(f"  {task.title}")


@cli.command()
@click.argument("task_id", type=int)
@click.confirmation_option(prompt="Are you sure you want to delete this task?")
def delete(task_id: int):
    """Delete a task."""
    storage = TaskStorage()
    task = storage.get_task(task_id)

    if not task:
        click.echo(click.style(f"✗ Task {task_id} not found.", fg="red"))
        return

    storage.delete_task(task_id)
    click.echo(click.style(f"✓ Task {task_id} deleted successfully!", fg="green"))
    click.echo(f"  {task.title}")


@cli.command()
@click.argument("task_id", type=int)
def show(task_id: int):
    """Show detailed information about a task."""
    storage = TaskStorage()
    task = storage.get_task(task_id)

    if not task:
        click.echo(click.style(f"✗ Task {task_id} not found.", fg="red"))
        return

    click.echo(click.style("\nTask Details:", fg="blue", bold=True))
    click.echo("-" * 60)
    click.echo(f"ID:           {task.task_id}")
    click.echo(f"Title:        {task.title}")
    click.echo(f"Priority:     {task.priority.value}")
    click.echo(f"Status:       {task.status.value}")
    click.echo(f"Created:      {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
    if task.completed_at:
        click.echo(f"Completed:    {task.completed_at.strftime('%Y-%m-%d %H:%M:%S')}")
    click.echo("-" * 60)


@cli.command()
@click.confirmation_option(prompt="Are you sure you want to delete ALL tasks?")
def clear():
    """Delete all tasks."""
    storage = TaskStorage()
    storage.clear_all()
    click.echo(click.style("✓ All tasks cleared!", fg="green"))


if __name__ == "__main__":
    cli()
