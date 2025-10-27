# Contributing to Task Manager CLI

Thank you for considering contributing to Task Manager CLI! This document provides guidelines and instructions for contributing.

## Code of Conduct

By participating in this project, you agree to maintain a respectful and inclusive environment for everyone.

## How to Contribute

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates. When creating a bug report, include:

- A clear and descriptive title
- Steps to reproduce the issue
- Expected behavior vs actual behavior
- Your environment (OS, Python version, etc.)
- Any relevant logs or error messages

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- A clear and descriptive title
- Detailed description of the proposed feature
- Why this enhancement would be useful
- Possible implementation approach

### Pull Requests

1. Fork the repository
2. Create a new branch from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. Make your changes following our coding standards

4. Add or update tests as needed

5. Ensure all tests pass:
   ```bash
   pytest tests/
   ```

6. Update documentation if needed

7. Commit your changes using clear commit messages:
   ```bash
   git commit -m "Add feature: brief description"
   ```

8. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

9. Open a Pull Request with a clear description of changes

## Development Setup

1. Clone your fork:
```bash
git clone https://github.com/your-username/task-manager-cli.git
cd task-manager-cli
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install development dependencies:
```bash
pip install -r requirements-dev.txt
pip install -e .
```

## Coding Standards

### Style Guide

- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Keep functions small and focused
- Add docstrings to all functions and classes

### Code Formatting

We use `black` for code formatting:
```bash
black src/ tests/
```

### Linting

We use `flake8` for linting:
```bash
flake8 src/ tests/
```

### Type Hints

Use type hints for function signatures:
```python
def add_task(title: str, priority: str = "medium") -> Task:
    pass
```

Check types with `mypy`:
```bash
mypy src/
```

## Testing

### Writing Tests

- Write tests for all new features
- Maintain test coverage above 80%
- Use descriptive test names

Example test structure:
```python
def test_task_creation():
    """Test that tasks are created with correct attributes."""
    task = Task(title="Test task", priority="high")
    assert task.title == "Test task"
    assert task.priority == "high"
    assert task.completed is False
```

### Running Tests

Run all tests:
```bash
pytest tests/
```

Run with coverage:
```bash
pytest --cov=taskmanager tests/
```

Run specific test file:
```bash
pytest tests/test_task.py
```

## Commit Message Guidelines

### Format

```
<type>: <subject>

<body>

<footer>
```

### Types

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

### Examples

```
feat: add task priority filtering

Implement ability to filter tasks by priority level.
Users can now use --priority flag with list command.

Closes #123
```

```
fix: resolve task deletion index error

Fix off-by-one error when deleting tasks from list.

Fixes #456
```

## Project Structure Guidelines

```
src/taskmanager/       # Main application code
├── __init__.py        # Package initialization
├── cli.py             # CLI interface and commands
├── task.py            # Task model and logic
└── storage.py         # Data persistence layer

tests/                 # Test files
├── __init__.py
├── test_task.py       # Tests for task module
└── test_storage.py    # Tests for storage module
```

## Documentation

- Update README.md for user-facing changes
- Add docstrings for all public functions and classes
- Update SETUP.md for installation or setup changes
- Include code examples for new features

## Questions?

Feel free to open an issue with the "question" label if you need clarification on anything.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
