# Task Manager CLI

A simple command-line task management application built with Python.

## Features

- Add, list, complete, and delete tasks
- Persistent storage using JSON
- Simple and intuitive command-line interface
- Color-coded task status
- Task prioritization

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/task-manager-cli.git
cd task-manager-cli
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install the application:
```bash
pip install -e .
```

## Usage

### Add a task
```bash
task-manager add "Complete project documentation" --priority high
```

### List all tasks
```bash
task-manager list
```

### Complete a task
```bash
task-manager complete 1
```

### Delete a task
```bash
task-manager delete 1
```

### Show help
```bash
task-manager --help
```

## Project Structure

```
task-manager-cli/
├── src/
│   └── taskmanager/
│       ├── __init__.py
│       ├── cli.py          # Command-line interface
│       ├── task.py         # Task model
│       └── storage.py      # Data persistence
├── tests/
│   ├── __init__.py
│   ├── test_task.py
│   └── test_storage.py
├── docs/
│   └── SETUP.md
├── .gitignore
├── LICENSE
├── README.md
├── CONTRIBUTING.md
├── requirements.txt
├── requirements-dev.txt
└── setup.py
```

## Development

### Running Tests

```bash
pytest tests/
```

### Code Formatting

```bash
black src/
flake8 src/
```

### Type Checking

```bash
mypy src/
```

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with Python
- Uses Click for CLI interface
- Colorama for colored terminal output

## Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check existing issues for solutions
- Review the documentation in the `docs/` folder

## Roadmap

- [ ] Add task categories/tags
- [ ] Implement due dates and reminders
- [ ] Add task search functionality
- [ ] Export tasks to CSV/JSON
- [ ] Add task notes and descriptions
