# Quickstart Guide: CLI Todo Application (Phase 1)

**Feature**: `001-cli-todo-app`
**Target Audience**: Developers implementing this feature
**Last Updated**: 2025-12-29

## Overview

This guide helps developers quickly set up their environment and start implementing the CLI Todo Application following the Test-Driven Development (TDD) workflow defined in the Constitution.

## Prerequisites

Before starting, ensure you have:

- **WSL 2 (Ubuntu)** installed and running on Windows
- **Python 3.13+** installed in WSL (`python3.13 --version`)
- **pip** package manager (`python3.13 -m pip --version`)
- **venv** module (usually included with Python 3.13+)
- **Git** for version control

### Verify Prerequisites

```bash
# Check WSL version
wsl --list --verbose

# Check Python version (must be 3.13+)
python3.13 --version

# Check pip
python3.13 -m pip --version

# Check Git
git --version
```

## Quick Setup (5 Minutes)

### Step 1: Navigate to Project Directory

```bash
# Open WSL terminal and navigate to project root
cd "/mnt/c/Users/Computer Technology/OneDrive/Desktop/Gemini_CLI_Project_Practice/The_Evolution_of_Todo"
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python3.13 -m venv .venv

# Activate virtual environment
source .venv/bin/activate

# Verify activation (should see (.venv) in prompt)
which python
```

### Step 3: Create Requirements Files

Create `requirements.txt` (runtime dependencies):

```bash
cat > requirements.txt << 'EOF'
# Phase 1: No external runtime dependencies
# Standard library only
EOF
```

Create `requirements-dev.txt` (development dependencies):

```bash
cat > requirements-dev.txt << 'EOF'
pytest>=8.0.0
pytest-cov>=4.1.0
mypy>=1.8.0
black>=24.0.0
ruff>=0.1.0
EOF
```

### Step 4: Install Dependencies

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Verify installations
pytest --version
mypy --version
black --version
ruff --version
```

### Step 5: Create Project Structure

```bash
# Create source directories
mkdir -p src/models src/services src/cli

# Create test directories
mkdir -p tests/unit tests/integration

# Create docs directory
mkdir -p docs

# Create __init__.py files
touch src/__init__.py
touch src/models/__init__.py
touch src/services/__init__.py
touch src/cli/__init__.py
touch tests/__init__.py
touch tests/unit/__init__.py
touch tests/integration/__init__.py
```

### Step 6: Create Configuration Files

Create `pyproject.toml`:

```bash
cat > pyproject.toml << 'EOF'
[tool.black]
line-length = 100
target-version = ['py313']
include = '\.pyi?$'
exclude = '''
/(
    \.git
  | \.venv
  | build
  | dist
)/
'''

[tool.ruff]
line-length = 100
target-version = "py313"
select = [
    "E",   # pycodestyle errors
    "W",   # pycodestyle warnings
    "F",   # pyflakes
    "I",   # isort
    "N",   # pep8-naming
    "UP",  # pyupgrade
    "B",   # flake8-bugbear
]
ignore = []

[tool.ruff.per-file-ignores]
"__init__.py" = ["F401"]

[tool.mypy]
python_version = "3.13"
strict = true
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
disallow_any_unimported = false
no_implicit_optional = true
warn_redundant_casts = true
warn_unused_ignores = true
warn_no_return = true
check_untyped_defs = true

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = "-v --strict-markers"

[tool.coverage.run]
source = ["src"]
omit = ["tests/*", ".venv/*"]

[tool.coverage.report]
exclude_lines = [
    "pragma: no cover",
    "def __repr__",
    "raise AssertionError",
    "raise NotImplementedError",
    "if __name__ == .__main__.:",
]
EOF
```

Create `.gitignore`:

```bash
cat > .gitignore << 'EOF'
# Virtual environment
.venv/
venv/
ENV/

# Python cache
__pycache__/
*.py[cod]
*$py.class
*.so

# Testing
.pytest_cache/
.coverage
htmlcov/
.tox/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Build artifacts
build/
dist/
*.egg-info/
EOF
```

### Step 7: Verify Setup

```bash
# Run pytest (should find no tests yet)
pytest

# Run mypy (should pass with no files to check yet)
mypy src/

# Run ruff (should pass with no files yet)
ruff check src/

# Run black (should pass with no files yet)
black --check src/
```

## TDD Workflow

### Red-Green-Refactor Cycle

1. **RED**: Write a failing test
2. **GREEN**: Write minimal code to pass the test
3. **REFACTOR**: Clean up code while keeping tests green

### Example: Implementing Todo Model

#### Step 1: RED - Write Failing Test

Create `tests/unit/test_todo.py`:

```python
"""Unit tests for Todo model."""

from datetime import datetime, timezone
import pytest
from src.models.todo import Todo
from src.models.exceptions import ValidationError


def test_create_valid_todo():
    """Test creating a valid todo."""
    todo = Todo(
        id=1,
        title="Buy groceries",
        description="Milk, eggs, bread",
        status=False,
        created_at=datetime.now(timezone.utc)
    )
    assert todo.id == 1
    assert todo.title == "Buy groceries"
    assert todo.description == "Milk, eggs, bread"
    assert todo.status is False
    assert isinstance(todo.created_at, datetime)


def test_empty_title_raises_error():
    """Test that empty title raises ValidationError."""
    with pytest.raises(ValidationError, match="Title cannot be empty"):
        Todo(
            id=1,
            title="",
            description="Test",
            status=False,
            created_at=datetime.now(timezone.utc)
        )
```

Run test (should fail):

```bash
pytest tests/unit/test_todo.py
# Expected: ModuleNotFoundError (todo.py doesn't exist yet)
```

#### Step 2: GREEN - Implement Minimal Code

Create `src/models/exceptions.py`:

```python
"""Custom exception classes."""

class ValidationError(Exception):
    """Raised when input validation fails."""
    pass
```

Create `src/models/todo.py`:

```python
"""Todo model."""

from dataclasses import dataclass
from datetime import datetime
from src.models.exceptions import ValidationError


@dataclass
class Todo:
    """Represents a single todo item."""
    id: int
    title: str
    description: str
    status: bool
    created_at: datetime

    def __post_init__(self) -> None:
        """Validate todo fields after initialization."""
        if not self.title or not self.title.strip():
            raise ValidationError("Title cannot be empty.")
```

Run test (should pass):

```bash
pytest tests/unit/test_todo.py
# Expected: 2 passed
```

#### Step 3: REFACTOR - Clean Up

Add more validation, docstrings, type hints:

```python
"""Todo model with comprehensive validation."""

from dataclasses import dataclass
from datetime import datetime
from src.models.exceptions import ValidationError


@dataclass
class Todo:
    """
    Represents a single todo item.

    Attributes:
        id: Unique positive integer identifier
        title: Required task description (1-100 chars)
        description: Optional detailed description (0-500 chars)
        status: Completion status (True=complete, False=incomplete)
        created_at: UTC timestamp of creation
    """
    id: int
    title: str
    description: str
    status: bool
    created_at: datetime

    def __post_init__(self) -> None:
        """Validate todo fields after initialization."""
        # Validate title
        if not self.title or not self.title.strip():
            raise ValidationError("Title cannot be empty.")
        if len(self.title) > 100:
            raise ValidationError(
                f"Title must be 100 characters or less. "
                f"You entered {len(self.title)} characters."
            )

        # Validate description
        if len(self.description) > 500:
            raise ValidationError(
                f"Description must be 500 characters or less. "
                f"You entered {len(self.description)} characters."
            )
```

Run tests again:

```bash
pytest tests/unit/test_todo.py
# Expected: All tests still pass
```

## Development Commands

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/unit/test_todo.py

# Run with coverage
pytest --cov=src --cov-report=term-missing

# Run with coverage HTML report
pytest --cov=src --cov-report=html
# Open htmlcov/index.html in browser
```

### Code Quality

```bash
# Type checking (strict mode)
mypy src/

# Linting
ruff check src/

# Formatting (check only)
black --check src/

# Formatting (apply changes)
black src/

# Run all quality checks
mypy src/ && ruff check src/ && black --check src/ && pytest
```

### Running the Application

```bash
# From project root with activated venv
python -m src.main
```

## Implementation Order

Follow this order to implement the application (aligned with plan.md):

### Phase 1: Model Layer
1. Create `src/models/exceptions.py` with custom exceptions
2. Create tests for Todo model (`tests/unit/test_todo.py`)
3. Implement `src/models/todo.py` with validation
4. Run tests and ensure 100% coverage for models

### Phase 2: Service Layer
1. Create tests for TodoService (`tests/unit/test_todo_service.py`)
2. Implement `src/services/todo_service.py` with CRUD operations
3. Test ID generation, dual storage, error handling
4. Run tests and ensure 80%+ coverage for services

### Phase 3: CLI Layer
1. Create tests for display formatting (`tests/unit/test_display.py`)
2. Implement `src/cli/display.py`
3. Create integration tests (`tests/integration/test_cli_integration.py`)
4. Implement `src/cli/menu.py` with mocked I/O
5. Run all tests

### Phase 4: Integration
1. Implement `src/main.py`
2. Run end-to-end integration tests
3. Manual testing of full application
4. Ensure all quality gates pass

## Quality Gates (Before Commit)

Before committing any code, ensure:

- [ ] All tests pass (`pytest`)
- [ ] Type checking passes (`mypy src/`)
- [ ] Linting passes (`ruff check src/`)
- [ ] Code is formatted (`black src/`)
- [ ] Coverage ≥ 80% (`pytest --cov=src`)

Run all checks:

```bash
pytest --cov=src --cov-report=term-missing && \
mypy src/ && \
ruff check src/ && \
black --check src/
```

## Troubleshooting

### Python Version Mismatch

**Problem**: `python3.13` command not found

**Solution**: Install Python 3.13 in WSL:
```bash
sudo apt update
sudo apt install software-properties-common
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.13 python3.13-venv python3.13-dev
```

### Virtual Environment Issues

**Problem**: Virtual environment not activating

**Solution**: Ensure you're using the correct activation command:
```bash
source .venv/bin/activate  # Linux/WSL
# NOT: .venv\Scripts\activate (Windows)
```

### Import Errors

**Problem**: `ModuleNotFoundError` when running tests

**Solution**: Ensure you're running from project root with venv activated:
```bash
cd /path/to/The_Evolution_of_Todo
source .venv/bin/activate
pytest
```

### Type Checking Errors

**Problem**: mypy reports errors on valid code

**Solution**: Check `pyproject.toml` configuration and ensure all functions have type hints:
```python
def my_function(arg: str) -> int:  # Good
    ...

def my_function(arg):  # Bad - mypy will complain in strict mode
    ...
```

## Resources

- **Specification**: [spec.md](./spec.md) - Feature requirements and acceptance criteria
- **Implementation Plan**: [plan.md](./plan.md) - Architecture and design decisions
- **Data Model**: [data-model.md](./data-model.md) - Entity definitions and validation rules
- **Constitution**: [.specify/memory/constitution.md](../../.specify/memory/constitution.md) - Project principles and standards

## Next Steps

1. Review the [Implementation Plan](./plan.md) to understand the architecture
2. Review the [Data Model](./data-model.md) to understand the Todo entity
3. Start implementing following the TDD workflow (Red-Green-Refactor)
4. Run `/sp.tasks` to generate detailed implementation tasks
5. Run `/sp.implement` to begin task execution

## Getting Help

If you encounter issues:

1. Check the [plan.md](./plan.md) for architectural guidance
2. Review the [spec.md](./spec.md) for requirements clarification
3. Consult the [constitution.md](../../.specify/memory/constitution.md) for standards and constraints
4. Review test examples in this guide
5. Check error messages from pytest, mypy, ruff, and black for specific issues

Happy coding! Remember: **Test First, Code Second, Refactor Third**.
