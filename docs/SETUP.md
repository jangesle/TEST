# Setup Instructions

This document provides detailed setup instructions for Task Manager CLI.

## System Requirements

- Python 3.8 or higher
- pip (Python package installer)
- Git (for cloning the repository)

### Checking Python Version

```bash
python --version
# or
python3 --version
```

If you don't have Python 3.8+, download it from [python.org](https://www.python.org/downloads/).

## Installation Methods

### Method 1: Install from Source (Recommended for Development)

1. Clone the repository:
```bash
git clone https://github.com/yourusername/task-manager-cli.git
cd task-manager-cli
```

2. Create and activate a virtual environment:

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

3. Install the package in development mode:
```bash
pip install -e .
```

4. (Optional) Install development dependencies:
```bash
pip install -r requirements-dev.txt
```

### Method 2: Install from PyPI (Once Published)

```bash
pip install task-manager-cli
```

### Method 3: Install from GitHub

```bash
pip install git+https://github.com/yourusername/task-manager-cli.git
```

## Verifying Installation

After installation, verify it works:

```bash
task-manager --version
```

You should see the version number displayed.

## Configuration

Task Manager CLI stores data in `~/.taskmanager/tasks.json` by default.

To use a custom storage location, set the `TASKMANAGER_STORAGE` environment variable:

**On macOS/Linux:**
```bash
export TASKMANAGER_STORAGE=/path/to/custom/tasks.json
```

**On Windows:**
```bash
set TASKMANAGER_STORAGE=C:\path\to\custom\tasks.json
```

## Quick Start

1. Add your first task:
```bash
task-manager add "Buy groceries" --priority high
```

2. List all tasks:
```bash
task-manager list
```

3. Complete a task:
```bash
task-manager complete 1
```

4. Get help:
```bash
task-manager --help
```

## Troubleshooting

### Command Not Found

If you get a "command not found" error after installation:

1. Make sure your virtual environment is activated
2. Try using the full path to the command
3. Check that the installation directory is in your PATH

### Permission Errors

If you encounter permission errors during installation:

**Don't use sudo with pip**. Instead, use a virtual environment or install with the `--user` flag:

```bash
pip install --user -e .
```

### Import Errors

If you see import errors when running the application:

1. Make sure you're in the correct virtual environment
2. Reinstall dependencies:
```bash
pip install -r requirements.txt
```

### Storage File Issues

If tasks aren't persisting:

1. Check that `~/.taskmanager/` directory exists and is writable
2. Verify the `tasks.json` file isn't corrupted
3. You can delete `~/.taskmanager/tasks.json` to start fresh (this will delete all tasks)

## Development Setup

For contributors who want to work on the codebase:

1. Fork and clone the repository

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install development dependencies:
```bash
pip install -r requirements-dev.txt
pip install -e .
```

4. Install pre-commit hooks (if available):
```bash
pre-commit install
```

5. Run tests to verify setup:
```bash
pytest tests/
```

6. Run linters:
```bash
black src/
flake8 src/
mypy src/
```

## Updating

To update to the latest version:

**If installed from source:**
```bash
git pull origin main
pip install -e .
```

**If installed from PyPI:**
```bash
pip install --upgrade task-manager-cli
```

## Uninstalling

To uninstall Task Manager CLI:

```bash
pip uninstall task-manager-cli
```

To also remove stored data:

**On macOS/Linux:**
```bash
rm -rf ~/.taskmanager
```

**On Windows:**
```bash
rmdir /s %USERPROFILE%\.taskmanager
```

## Getting Help

If you encounter issues:

1. Check this setup guide
2. Review the main [README.md](../README.md)
3. Search existing [GitHub issues](https://github.com/yourusername/task-manager-cli/issues)
4. Open a new issue with details about your problem

## Next Steps

- Read the [CONTRIBUTING.md](../CONTRIBUTING.md) guide if you want to contribute
- Check out the main [README.md](../README.md) for usage examples
- Explore the source code in `src/taskmanager/`
