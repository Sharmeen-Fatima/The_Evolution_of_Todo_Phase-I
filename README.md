# CLI Todo Application (Phase 1)

A Python command-line todo application with in-memory storage, built following strict Test-Driven Development (TDD) principles.

## Features

The CLI Todo Application provides 6 core operations:

1. **Add a todo** - Create new todos with title and optional description
2. **View all todos** - Display all todos in chronological order
3. **Update a todo** - Modify title and/or description of existing todos
4. **Delete a todo** - Remove todos from the list
5. **Toggle status** - Mark todos as complete or incomplete
6. **Exit** - Clean application exit

## Requirements

- **Python**: 3.13+ (tested with Python 3.14)
- **Platform**: Windows (WSL 2 / Ubuntu) or Linux
- **Dependencies**: Standard library only (no external packages required for runtime)

## Installation

### 1. Clone or Download the Project

```bash
cd /path/to/The_Evolution_of_Todo
```

### 2. Create a Virtual Environment

```bash
python3.13 -m venv .venv
```

### 3. Activate the Virtual Environment

**On Windows (WSL 2/PowerShell):**
```bash
.venv\Scripts\activate
```

**On Linux/macOS:**
```bash
source .venv/bin/activate
```

### 4. Install Development Dependencies (Optional)

If you want to run tests or development tools:

```bash
pip install -r requirements-dev.txt
```

## Usage

### Running the Application

From the project root with the virtual environment activated:

```bash
python -m src.main
```

Or on Windows:

```bash
.venv\Scripts\python.exe -m src.main
```

### Interactive Menu

Once started, you'll see an interactive menu:

```
==================================================
TODO APPLICATION - MAIN MENU
==================================================
1. Add a new todo
2. View all todos
3. Update a todo
4. Delete a todo
5. Toggle todo status (complete/incomplete)
6. Exit
==================================================

Enter your choice (1-6):
```

Simply enter the number corresponding to your desired action and follow the prompts.

### Example Workflow

1. **Add a todo**: Select option 1, enter a title and description
2. **View all**: Select option 2 to see your todos
3. **Toggle status**: Select option 5 and enter the todo ID to mark as complete
4. **Exit**: Select option 6 to exit the application

## Important Notes

### In-Memory Storage

**Phase 1 uses in-memory storage** - all data is stored in RAM and will be **lost when the application exits**. This is expected behavior for Phase 1.

- Todos are not saved to disk
- Data is cleared when you close the application
- Each session starts fresh with an empty todo list

Future phases will add persistence (JSON files, SQLite, PostgreSQL).

### Input Validation

The application enforces the following constraints:

- **Todo titles**: Required, 1-100 characters (after trimming whitespace)
- **Todo descriptions**: Optional, 0-500 characters
- **Todo IDs**: Positive integers, auto-generated sequentially

All invalid inputs are caught and display user-friendly error messages.

### ID Management

- Todo IDs are assigned sequentially starting from 1
- IDs are **never reused** after deletion
- Example: If you delete todo ID 2, the next todo created will still get the next sequential ID (not 2)

## Development

### Running Tests

```bash
# All tests
pytest

# With coverage report
pytest --cov=src --cov-report=term-missing --cov-report=html

# Specific test file
pytest tests/unit/test_todo_service.py
```

### Code Quality Checks

```bash
# Type checking
mypy src/ --strict

# Code formatting
black src/ tests/

# Linting
ruff check src/ tests/
```

### Project Structure

```
src/
├── models/          # Data models (Todo, Exceptions)
├── services/        # Business logic (TodoService)
├── cli/             # User interface (Menu, Display)
└── main.py          # Application entry point

tests/
├── unit/            # Unit tests for each module
└── integration/     # Integration tests for CLI
```

## Technical Details

- **Architecture**: 3-layer (Models, Services, CLI)
- **Storage**: In-memory (list for order, dict for O(1) lookup)
- **Testing**: TDD with pytest (62 tests, 82% coverage)
- **Type Safety**: mypy strict mode (100% typed)
- **Code Quality**: black formatting, ruff linting

## Future Phases

This is **Phase 1** of the Todo Evolution project. Future phases will add:

- **Phase 2**: File-based persistence (JSON/CSV export/import)
- **Phase 3**: Advanced features (search, filters, categories, priorities, due dates)
- **Phase 4**: Multi-user support with authentication
- **Phase 5**: Web interface or API

## Troubleshooting

### Application Won't Start

- Verify Python version: `python --version` (should be 3.13+)
- Ensure virtual environment is activated (you should see `(.venv)` in your prompt)
- Check you're in the project root directory

### Import Errors

- Make sure you're running from the project root
- Use `python -m src.main` (not `python src/main.py`)

### Tests Failing

- Ensure development dependencies are installed: `pip install -r requirements-dev.txt`
- Run from project root: `pytest`

## License

This project is part of the Spec-Driven Development practice series.

## Support

For issues or questions, please refer to the documentation in `specs/001-cli-todo-app/`.
