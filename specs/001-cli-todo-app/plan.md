# Implementation Plan: CLI Todo Application (Phase 1)

**Branch**: `001-cli-todo-app` | **Date**: 2025-12-29 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-cli-todo-app/spec.md`

## Summary

Build a Python 3.13+ command-line todo application with in-memory storage for Phase 1. The application provides interactive menu-driven CRUD operations (add, view, update, delete, toggle status) for managing todos with titles, descriptions, status, and timestamps. Implementation follows Test-Driven Development (TDD) with strict separation of concerns across models, services, and CLI layers.

**Technical Approach**: Use dataclasses for the Todo model, a service layer for business logic and in-memory storage, and a separate CLI layer for user interaction. All components will be fully type-hinted, tested with pytest, and validated with mypy strict mode.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Standard library only (datetime, sys, typing, dataclasses)
**Storage**: In-memory (Python list for ordered storage, dict for O(1) ID lookup)
**Testing**: pytest (unit tests), mypy (strict type checking), black (formatting), ruff (linting)
**Target Platform**: WSL 2 (Ubuntu) command-line environment
**Project Type**: Single CLI application
**Performance Goals**:
- View all todos: < 1 second for lists up to 100 items
- Add/update/delete operations: < 10 seconds including user input
- Test suite execution: < 5 seconds total

**Constraints**:
- No database or file I/O for data persistence
- Title max 100 characters, description max 500 characters
- All data cleared on application exit (expected Phase 1 behavior)
- Functions max 20-30 lines, cyclomatic complexity ≤ 10
- 80% code coverage minimum

**Scale/Scope**:
- Single-user, single-session application
- Support for hundreds of todos in memory
- 6 core operations (add, view, update, delete, toggle status, exit)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### ✅ Principle I: Spec-Driven Development (NON-NEGOTIABLE)

- [x] Constitution created and ratified (v1.0.0)
- [x] Specification completed and validated (spec.md, 16/16 quality checks passed)
- [x] Plan in progress (this document)
- [ ] Tasks to be created next (`/sp.tasks`)
- [ ] Implementation follows TDD (Red-Green-Refactor)

**Status**: PASS - Following strict workflow sequence

### ✅ Principle II: Python 3.13+ Standards

- [x] Python 3.13+ required (specified in Technical Context)
- [x] Type hints planned for all functions and classes
- [x] Dataclasses planned for Todo model
- [x] PEP 8 compliance enforced via ruff linting
- [x] Modern Python idioms (f-strings, match statements where applicable)

**Status**: PASS - All standards will be enforced

### ✅ Principle III: In-Memory Storage Only (Phase 1 Constraint)

- [x] No database dependencies
- [x] No file I/O for persistence
- [x] In-memory data structures (list + dict) planned
- [x] Data cleared on exit (documented behavior)

**Status**: PASS - Fully compliant with Phase 1 constraints

### ✅ Principle IV: CLI-First Interface

- [x] Interactive menu-driven interface planned
- [x] Text-based input/output only
- [x] Errors to stderr, success to stdout
- [x] No GUI, web, or API interfaces

**Status**: PASS - Pure CLI implementation

### ✅ Principle V: Clean Code and Project Structure

- [x] Project structure follows Constitution (`/src` with models/services/cli, `/tests`)
- [x] Separation of concerns (models, services, CLI)
- [x] Functions kept small (20-30 lines max)
- [x] Cyclomatic complexity ≤ 10
- [x] Docstrings for all public functions/classes

**Status**: PASS - Architecture adheres to all structural requirements

### Development Workflow Compliance

- [x] TDD mandatory (Red-Green-Refactor cycle)
- [x] pytest for testing (80% coverage minimum)
- [x] mypy strict mode for type checking
- [x] black for code formatting
- [x] ruff for linting (zero warnings)
- [x] All quality gates before commit

**Status**: PASS - All workflow requirements will be enforced

### Security and Error Handling

- [x] Input validation planned (title/description length, ID validation)
- [x] Custom exception classes planned
- [x] User-friendly error messages (no stack traces to users)
- [x] Graceful error handling (no crashes)

**Status**: PASS - Security and error handling requirements addressed

**Overall Gate Status**: ✅ PASS - All Constitution principles satisfied, ready to proceed

## Project Structure

### Documentation (this feature)

```text
specs/001-cli-todo-app/
├── spec.md              # Feature specification (/sp.specify output)
├── plan.md              # This file (/sp.plan output)
├── data-model.md        # Data model documentation (/sp.plan output)
├── quickstart.md        # Developer quickstart guide (/sp.plan output)
├── tasks.md             # Implementation tasks (/sp.tasks output - NOT YET CREATED)
└── checklists/
    └── requirements.md  # Spec quality checklist
```

### Source Code (repository root)

```text
src/
├── models/
│   ├── __init__.py
│   ├── todo.py          # Todo dataclass with validation
│   └── exceptions.py    # Custom exception classes
├── services/
│   ├── __init__.py
│   └── todo_service.py  # Business logic and in-memory storage
├── cli/
│   ├── __init__.py
│   ├── menu.py          # Interactive menu and user input
│   └── display.py       # Output formatting and display
└── main.py              # Application entry point

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_todo.py     # Todo model tests
│   ├── test_exceptions.py
│   └── test_todo_service.py  # Service layer tests
├── integration/
│   ├── __init__.py
│   └── test_cli_integration.py  # End-to-end CLI tests
└── conftest.py          # Pytest fixtures and configuration

docs/
└── README.md            # User-facing documentation

.venv/                   # Virtual environment (not committed)
requirements.txt         # Runtime dependencies (minimal)
requirements-dev.txt     # Development dependencies (pytest, mypy, black, ruff)
pyproject.toml           # Project configuration (black, ruff, mypy settings)
.gitignore
```

**Structure Decision**: Single project structure chosen as this is a standalone CLI application with no frontend/backend split or mobile components. The three-layer architecture (models, services, CLI) provides clear separation of concerns while maintaining simplicity for Phase 1.

## Complexity Tracking

No Constitution violations - this section is not needed. All design decisions align with Constitutional principles.

## Architecture Overview

### Layered Architecture (3 Layers)

```text
┌─────────────────────────────────────────┐
│          CLI Layer (cli/)               │
│  - User interaction & menu navigation   │
│  - Input validation & prompts           │
│  - Output formatting & display          │
└─────────────────┬───────────────────────┘
                  │
                  ↓
┌─────────────────────────────────────────┐
│       Service Layer (services/)         │
│  - Business logic & validation          │
│  - In-memory storage management         │
│  - ID generation & todo operations      │
└─────────────────┬───────────────────────┘
                  │
                  ↓
┌─────────────────────────────────────────┐
│       Model Layer (models/)             │
│  - Todo dataclass definition            │
│  - Custom exceptions                    │
│  - Data validation rules                │
└─────────────────────────────────────────┘
```

**Layer Responsibilities**:

1. **Model Layer** (`models/`):
   - Define Todo dataclass with type hints
   - Enforce field constraints (title/description length)
   - Custom exception classes (TodoNotFoundError, ValidationError, etc.)
   - No business logic or storage logic

2. **Service Layer** (`services/`):
   - TodoService class manages in-memory storage (list + dict)
   - CRUD operations: add, get_all, get_by_id, update, delete, toggle_status
   - ID generation (sequential counter starting at 1)
   - Business logic validation (todo exists, valid input)
   - Raises custom exceptions on errors

3. **CLI Layer** (`cli/`):
   - Menu: Interactive menu loop, user input handling, menu selection
   - Display: Format and display todos, error messages, success confirmations
   - Input validation: Ensure user inputs are correct types before passing to service
   - Catch service exceptions and display user-friendly messages

### Data Flow

```text
User Input → CLI Layer → Service Layer → Model Layer
                ↓              ↓             ↓
           Validation    Business Logic  Data Structure
                ↓              ↓             ↓
           Display ← Service Response ← Model Instance
```

**Example Flow (Add Todo)**:

1. User selects "Add Todo" from menu
2. CLI prompts for title and description
3. CLI validates: title non-empty, lengths within limits
4. CLI calls `todo_service.add_todo(title, description)`
5. Service creates Todo instance with auto-generated ID and timestamp
6. Service stores Todo in list and dict
7. Service returns created Todo
8. CLI displays success message with todo details
9. Menu loop continues

**Example Flow (Error Handling)**:

1. User selects "Update Todo"
2. CLI prompts for ID
3. CLI validates ID is a positive integer
4. CLI calls `todo_service.update_todo(id, new_title, new_description)`
5. Service checks if todo with ID exists
6. If not found: Service raises `TodoNotFoundError`
7. CLI catches exception and displays: "Error: Todo ID {id} not found. Please check your todo list."
8. Menu loop continues

### Key Design Decisions

#### Decision 1: Dual Storage (List + Dict)

**Rationale**: Use both a list (for ordered iteration) and a dict (for O(1) ID lookup).

**Alternatives Considered**:
- List only: O(n) lookup for updates/deletes - acceptable for Phase 1 but dict is simple to add
- Dict only: Requires manual sorting by created_at when displaying - more complex
- Single OrderedDict: Python dicts maintain insertion order (3.7+), but two structures are clearer

**Trade-offs**: Slightly more memory (dict stores references), must keep in sync on add/delete. Benefit: O(1) lookup for common operations, simple chronological display.

**Implementation**: Service layer maintains `_todos_list: list[Todo]` and `_todos_dict: dict[int, Todo]` as private attributes. Add/delete operations update both structures.

#### Decision 2: Dataclass for Todo Model

**Rationale**: Use Python dataclass for Todo with auto-generated `__init__`, `__repr__`, `__eq__`.

**Alternatives Considered**:
- NamedTuple: Immutable, but we need mutable status/title/description
- Regular class: More boilerplate, dataclass is idiomatic for data structures
- TypedDict: No runtime validation, less type safety

**Trade-offs**: Dataclass provides clean syntax, type hints, but requires Python 3.7+ (we have 3.13+).

**Implementation**:
```python
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Todo:
    id: int
    title: str
    description: str
    status: bool
    created_at: datetime
```

#### Decision 3: Sequential ID Generation

**Rationale**: Simple counter starting at 1, increment on each add, never reuse.

**Alternatives Considered**:
- UUID: Overkill for single-session, in-memory application
- Hash-based: Complex, unnecessary
- Reuse deleted IDs: Violates Constitution requirement (FR-020)

**Trade-offs**: IDs can grow unbounded in long sessions, but acceptable for Phase 1 scale.

**Implementation**: Service maintains `_next_id: int` counter, initialized to 1, incremented after each add.

#### Decision 4: Custom Exception Classes

**Rationale**: Create domain-specific exceptions for better error handling and clarity.

**Exceptions Planned**:
- `TodoNotFoundError(Exception)`: Raised when todo ID doesn't exist
- `ValidationError(Exception)`: Raised for invalid input (empty title, length violations)
- `InvalidIDError(ValidationError)`: Raised for non-positive integer IDs

**Alternatives Considered**:
- Use built-in exceptions (ValueError, KeyError): Less semantic, harder to catch specific errors
- Error codes/tuples: Not Pythonic, exceptions are idiomatic

**Trade-offs**: More classes to maintain, but improves code clarity and error handling.

#### Decision 5: Separate Display Module

**Rationale**: Keep display/formatting logic separate from menu/input logic.

**Responsibilities**:
- `menu.py`: Menu loop, user input, route to operations
- `display.py`: Format todos for display, format error messages, format success messages

**Alternatives Considered**:
- Single CLI module: Violates single responsibility principle
- Display in service layer: Mixes business logic with presentation

**Trade-offs**: More files, but cleaner separation and easier testing.

#### Decision 6: Input Validation in Both CLI and Service Layers

**Rationale**: Defense in depth - CLI validates format, service validates business rules.

**CLI Validation**:
- ID is a positive integer
- Title is non-empty (after strip)
- Title length ≤ 100 characters
- Description length ≤ 500 characters

**Service Validation**:
- Todo exists for update/delete/toggle operations
- Re-validate title/description constraints (in case service is called from elsewhere in future)

**Alternatives Considered**:
- Validation only in service: CLI would pass bad input, service catches it - works but less user-friendly
- Validation only in CLI: Service trusts CLI - brittle if service API is used elsewhere

**Trade-offs**: Some duplication, but provides robustness and better error messages at CLI level.

## Module Specifications

### src/models/todo.py

**Purpose**: Define the Todo data model with validation.

**Public API**:
```python
@dataclass
class Todo:
    """Represents a single todo item."""
    id: int
    title: str
    description: str
    status: bool  # True = complete, False = incomplete
    created_at: datetime

    def __post_init__(self) -> None:
        """Validate todo fields after initialization."""
        # Validate title: non-empty, max 100 chars
        # Validate description: max 500 chars
        # Raise ValidationError if invalid
```

**Dependencies**: datetime, dataclasses, models.exceptions

**Testing Strategy**: Unit tests for validation (empty title, too-long title, too-long description, valid creation)

### src/models/exceptions.py

**Purpose**: Define custom exception classes for the application.

**Public API**:
```python
class ValidationError(Exception):
    """Raised when input validation fails."""
    pass

class InvalidIDError(ValidationError):
    """Raised when an invalid ID is provided."""
    pass

class TodoNotFoundError(Exception):
    """Raised when a todo with the given ID is not found."""
    pass
```

**Dependencies**: None (standard library only)

**Testing Strategy**: Unit tests to ensure exceptions can be raised and caught

### src/services/todo_service.py

**Purpose**: Business logic and in-memory storage for todos.

**Public API**:
```python
class TodoService:
    """Service layer for managing todos in memory."""

    def __init__(self) -> None:
        """Initialize empty todo storage and ID counter."""
        self._todos_list: list[Todo] = []
        self._todos_dict: dict[int, Todo] = {}
        self._next_id: int = 1

    def add_todo(self, title: str, description: str = "") -> Todo:
        """
        Create and store a new todo.

        Args:
            title: Todo title (1-100 chars, non-empty)
            description: Todo description (0-500 chars)

        Returns:
            Created Todo instance

        Raises:
            ValidationError: If title/description invalid
        """
        pass

    def get_all_todos(self) -> list[Todo]:
        """
        Get all todos in creation order (oldest first).

        Returns:
            List of all todos (empty list if none exist)
        """
        pass

    def get_todo_by_id(self, todo_id: int) -> Todo:
        """
        Get a specific todo by ID.

        Args:
            todo_id: ID of the todo to retrieve

        Returns:
            Todo instance

        Raises:
            TodoNotFoundError: If todo with ID doesn't exist
        """
        pass

    def update_todo(self, todo_id: int, title: str | None = None,
                   description: str | None = None) -> Todo:
        """
        Update a todo's title and/or description.

        Args:
            todo_id: ID of the todo to update
            title: New title (if provided)
            description: New description (if provided)

        Returns:
            Updated Todo instance

        Raises:
            TodoNotFoundError: If todo with ID doesn't exist
            ValidationError: If new title/description invalid
        """
        pass

    def delete_todo(self, todo_id: int) -> None:
        """
        Delete a todo by ID.

        Args:
            todo_id: ID of the todo to delete

        Raises:
            TodoNotFoundError: If todo with ID doesn't exist
        """
        pass

    def toggle_todo_status(self, todo_id: int) -> Todo:
        """
        Toggle a todo's completion status (complete ↔ incomplete).

        Args:
            todo_id: ID of the todo to toggle

        Returns:
            Updated Todo instance

        Raises:
            TodoNotFoundError: If todo with ID doesn't exist
        """
        pass
```

**Dependencies**: models.todo, models.exceptions, datetime

**Testing Strategy**:
- Unit tests for each operation (add, get_all, get_by_id, update, delete, toggle)
- Test ID generation (sequential, no reuse)
- Test error cases (not found, validation failures)
- Test dual storage consistency (list and dict stay in sync)

### src/cli/menu.py

**Purpose**: Interactive menu and user input handling.

**Public API**:
```python
class TodoMenu:
    """Interactive CLI menu for todo operations."""

    def __init__(self, todo_service: TodoService) -> None:
        """Initialize menu with a todo service."""
        self._service = todo_service
        self._display = TodoDisplay()

    def run(self) -> None:
        """
        Run the main menu loop until user exits.
        Handles menu display, user selection, and operation routing.
        """
        pass

    def _handle_add_todo(self) -> None:
        """Prompt for and add a new todo."""
        pass

    def _handle_view_all(self) -> None:
        """Display all todos."""
        pass

    def _handle_update_todo(self) -> None:
        """Prompt for ID and update a todo."""
        pass

    def _handle_delete_todo(self) -> None:
        """Prompt for ID and delete a todo."""
        pass

    def _handle_toggle_status(self) -> None:
        """Prompt for ID and toggle a todo's status."""
        pass

    def _get_menu_choice(self) -> int:
        """Display menu and get user's choice (1-6)."""
        pass

    def _get_todo_id(self) -> int:
        """
        Prompt for and validate a todo ID.

        Returns:
            Valid positive integer ID

        Raises:
            InvalidIDError: If input is not a positive integer
        """
        pass

    def _get_title(self) -> str:
        """
        Prompt for and validate a todo title.

        Returns:
            Valid non-empty title (1-100 chars)

        Raises:
            ValidationError: If title is invalid
        """
        pass

    def _get_description(self) -> str:
        """
        Prompt for and validate a todo description.

        Returns:
            Valid description (0-500 chars, empty allowed)

        Raises:
            ValidationError: If description is invalid
        """
        pass
```

**Dependencies**: services.todo_service, cli.display, models.exceptions, sys

**Testing Strategy**:
- Integration tests with mocked input/output
- Test menu selection routing
- Test input validation (IDs, titles, descriptions)
- Test error handling and user-friendly messages

### src/cli/display.py

**Purpose**: Format and display output to users.

**Public API**:
```python
class TodoDisplay:
    """Handles formatting and display of todos and messages."""

    def show_menu(self) -> None:
        """Display the main menu options."""
        pass

    def show_todos(self, todos: list[Todo]) -> None:
        """
        Display all todos in a formatted list.

        Args:
            todos: List of todos to display
        """
        pass

    def show_todo(self, todo: Todo) -> None:
        """
        Display a single todo's details.

        Args:
            todo: Todo to display
        """
        pass

    def show_error(self, message: str) -> None:
        """
        Display an error message to stderr.

        Args:
            message: Error message to display
        """
        pass

    def show_success(self, message: str) -> None:
        """
        Display a success message to stdout.

        Args:
            message: Success message to display
        """
        pass

    def show_goodbye(self) -> None:
        """Display goodbye message when exiting."""
        pass

    def _format_todo(self, todo: Todo) -> str:
        """
        Format a single todo for display.

        Args:
            todo: Todo to format

        Returns:
            Formatted string representation of todo
        """
        pass

    def _format_status(self, status: bool) -> str:
        """
        Format status as human-readable string.

        Args:
            status: Boolean status (True = complete)

        Returns:
            "Complete" or "Incomplete"
        """
        pass
```

**Dependencies**: models.todo, sys

**Testing Strategy**:
- Unit tests for formatting functions
- Test status formatting (True → "Complete", False → "Incomplete")
- Test empty list display
- Test error message format (stderr)
- Test success message format (stdout)

### src/main.py

**Purpose**: Application entry point.

**Public API**:
```python
def main() -> None:
    """
    Main entry point for the todo CLI application.
    Initializes service and starts the menu loop.
    """
    service = TodoService()
    menu = TodoMenu(service)
    menu.run()

if __name__ == "__main__":
    main()
```

**Dependencies**: services.todo_service, cli.menu

**Testing Strategy**: Integration test that runs full application flow (add, view, exit)

## Testing Strategy

### Test Structure

```text
tests/
├── unit/
│   ├── test_todo.py              # Todo model validation tests
│   ├── test_exceptions.py        # Exception raising/catching tests
│   ├── test_todo_service.py      # Service layer business logic tests
│   └── test_display.py           # Display formatting tests
├── integration/
│   └── test_cli_integration.py   # End-to-end CLI flow tests
└── conftest.py                   # Shared fixtures
```

### Unit Test Coverage

**test_todo.py**:
- Valid todo creation
- Title validation (empty, too long, whitespace-only)
- Description validation (too long, empty allowed)
- Dataclass equality and representation

**test_todo_service.py**:
- Add todo: success, validation errors
- Get all todos: empty list, multiple todos in order
- Get by ID: success, not found
- Update todo: title only, description only, both, not found, validation errors
- Delete todo: success, not found, list/dict consistency
- Toggle status: incomplete → complete, complete → incomplete, not found
- ID generation: sequential, no reuse after delete

**test_display.py**:
- Format single todo
- Format todo list (empty, multiple)
- Format status (True/False)
- Error message format (stderr)
- Success message format (stdout)

### Integration Test Coverage

**test_cli_integration.py**:
- Full workflow: add → view → toggle → update → delete → exit
- Error handling: invalid menu choice, invalid ID, invalid title
- Edge cases: empty list view, delete then add (ID doesn't reuse)

### Coverage Requirements

- Minimum 80% code coverage (Constitution requirement)
- Focus on business logic and error paths
- Use pytest-cov to measure coverage

### Test Execution

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=term-missing

# Run specific test file
pytest tests/unit/test_todo_service.py

# Run with verbose output
pytest -v
```

## Development Workflow

### Phase 1: Setup and Infrastructure

1. Create project structure (directories, `__init__.py` files)
2. Set up virtual environment and install dependencies
3. Configure pytest, mypy, black, ruff in `pyproject.toml`
4. Create initial `conftest.py` with shared fixtures

### Phase 2: TDD Implementation (Red-Green-Refactor)

**Iteration 1: Model Layer**
1. RED: Write tests for Todo dataclass (test_todo.py)
2. GREEN: Implement Todo dataclass to pass tests
3. RED: Write tests for custom exceptions
4. GREEN: Implement custom exceptions
5. REFACTOR: Clean up, ensure type hints, docstrings

**Iteration 2: Service Layer**
1. RED: Write tests for TodoService.add_todo()
2. GREEN: Implement add_todo() to pass tests
3. RED: Write tests for TodoService.get_all_todos()
4. GREEN: Implement get_all_todos() to pass tests
5. Continue for each service method (get_by_id, update, delete, toggle)
6. REFACTOR: Ensure dual storage consistency, clean up

**Iteration 3: CLI Layer**
1. RED: Write tests for TodoDisplay formatting
2. GREEN: Implement display methods
3. RED: Write integration tests for TodoMenu
4. GREEN: Implement menu methods with mocked I/O
5. REFACTOR: Clean up, ensure error handling

**Iteration 4: Integration**
1. RED: Write end-to-end integration tests
2. GREEN: Implement main.py and ensure all pieces work together
3. REFACTOR: Final cleanup, documentation

### Phase 3: Quality Gates

Before each commit:
1. Run pytest (all tests must pass)
2. Run mypy (strict mode, no errors)
3. Run black (auto-format code)
4. Run ruff (no warnings)
5. Check coverage (≥ 80%)

### Phase 4: Documentation

1. Write README.md with usage instructions
2. Write quickstart.md for developers
3. Ensure all public functions have docstrings
4. Add inline comments for complex logic

## Error Handling Strategy

### Exception Hierarchy

```text
Exception
├── ValidationError (invalid input)
│   └── InvalidIDError (non-positive integer ID)
└── TodoNotFoundError (ID doesn't exist)
```

### Error Handling Flow

1. **CLI Layer**: Catch all exceptions, display user-friendly messages
2. **Service Layer**: Raise domain-specific exceptions
3. **Model Layer**: Raise ValidationError on constraint violations

### User-Friendly Error Messages

| Exception | User Message |
|-----------|--------------|
| ValidationError (empty title) | "Error: Title cannot be empty." |
| ValidationError (title too long) | "Error: Title must be 100 characters or less. You entered {len} characters." |
| ValidationError (description too long) | "Error: Description must be 500 characters or less. You entered {len} characters." |
| InvalidIDError | "Error: Please enter a valid positive number for the todo ID." |
| TodoNotFoundError | "Error: Todo ID {id} not found. Please check your todo list." |
| Invalid menu choice | "Error: Invalid choice. Please select a number from 1 to 6." |

### Graceful Degradation

- All errors handled without crashing
- Menu loop continues after errors
- Clear guidance provided to user
- Errors written to stderr, normal output to stdout

## Deployment and Execution

### Prerequisites

- WSL 2 (Ubuntu) installed and running
- Python 3.13+ installed in WSL
- pip and venv available

### Setup Instructions

```bash
# Clone repository (or navigate to project directory)
cd /path/to/The_Evolution_of_Todo

# Create virtual environment
python3.13 -m venv .venv

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### Running the Application

```bash
# From project root with activated venv
python -m src.main
```

### Running Tests

```bash
# All tests
pytest

# With coverage
pytest --cov=src --cov-report=html

# Specific test file
pytest tests/unit/test_todo_service.py
```

### Code Quality Checks

```bash
# Type checking
mypy src/

# Linting
ruff check src/

# Formatting (check)
black --check src/

# Formatting (apply)
black src/
```

## Future Considerations (Out of Scope for Phase 1)

### Persistence (Phase 2)

- Add file I/O for JSON/CSV export/import
- Consider SQLite for local database
- Migration path: Add persistence layer below service layer

### Advanced Features (Phase 3+)

- Search and filter todos
- Categories, tags, or labels
- Priority levels and due dates
- Sorting options (by status, priority, due date)
- Undo/redo functionality
- Command-line arguments for direct operations

### User Experience Enhancements

- Color-coded output (rich library)
- Interactive selection (pick library)
- Progress bars for bulk operations
- Configuration file for user preferences

### Multi-User Support (Phase 4+)

- User authentication
- Separate todo lists per user
- Shared/collaborative todos

## Risks and Mitigations

### Risk 1: ID Counter Overflow

**Likelihood**: Low (would require 2^31 - 1 todos in one session)
**Impact**: Low (Phase 1 is single-session)
**Mitigation**: Use Python int (unbounded), document limitation for future phases

### Risk 2: In-Memory Limit Exceeded

**Likelihood**: Low (hundreds of todos fit easily in memory)
**Impact**: Medium (application could slow down or crash)
**Mitigation**: Accept limitation for Phase 1, document in README, address in Phase 2 with persistence

### Risk 3: List/Dict Inconsistency

**Likelihood**: Medium (if add/delete logic has bugs)
**Impact**: High (data integrity issues)
**Mitigation**: Comprehensive unit tests for add/delete, ensure both structures updated atomically

### Risk 4: Input Validation Bypass

**Likelihood**: Low (dual validation in CLI and service)
**Impact**: Medium (could cause crashes or data issues)
**Mitigation**: Defense in depth, extensive edge case testing, fuzzing if time permits

### Risk 5: Test Coverage Gaps

**Likelihood**: Medium (easy to miss edge cases)
**Impact**: High (bugs in production)
**Mitigation**: TDD workflow enforces test-first, use pytest-cov to identify gaps, aim for >80% coverage

## Success Criteria Validation

| Success Criterion | Validation Method |
|-------------------|-------------------|
| SC-001: Add todo in < 10 seconds | Manual testing, stopwatch |
| SC-002: View todos < 1 second for 100 items | Performance test with 100 pre-populated todos |
| SC-003: All operations succeed on first attempt | Integration tests, manual user testing |
| SC-004: 100% invalid inputs caught | Edge case unit tests for all validation |
| SC-005: No crashes from user input | Fuzzing tests, error handling integration tests |
| SC-006: Distinguish complete/incomplete at a glance | Manual review of display output |
| SC-007: Chronological order in list | Unit test for get_all_todos() ordering |
| SC-008: Clean exit without errors | Integration test for exit flow |
| SC-009: Intuitive menu navigation | Manual user testing, no documentation needed |

## Architectural Decision Records (ADRs)

**Note**: Based on Constitution guidelines, architectural decisions detected during planning should be documented. However, the decisions in this plan are straightforward and align with common Python best practices. No significant architectural decisions requiring formal ADRs have been identified.

If during implementation we encounter decisions that meet the ADR criteria (long-term impact, multiple viable alternatives, cross-cutting concerns), we will run `/sp.adr <decision-title>` to document them.

## Next Steps

1. **Validate Plan**: Review this plan against Constitution and spec
2. **Create Tasks** (`/sp.tasks`): Break down implementation into testable tasks
3. **Implement** (`/sp.implement`): Execute tasks following TDD workflow
4. **Review**: Code review and quality gates
5. **Document**: Finalize README and quickstart guide
6. **Deliver**: Phase 1 complete and ready for user testing

**Ready for**: `/sp.tasks` command to generate implementation tasks.
