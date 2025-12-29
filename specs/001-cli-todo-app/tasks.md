# Tasks: CLI Todo Application (Phase 1)

**Input**: Design documents from `/specs/001-cli-todo-app/`
**Prerequisites**: plan.md (✓), spec.md (✓), constitution.md (✓)

**Tests**: Test-Driven Development (TDD) is MANDATORY per Constitution. All test tasks include RED-phase verification (tests must FAIL before implementation).

**Organization**: Tasks are grouped by layer (Model → Service → CLI → Integration) with dependencies clearly marked.

## Format: `[ID] [P?] [Layer] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Layer]**: Which layer this task belongs to (SETUP, MODEL, SERVICE, CLI, MAIN, POLISH)
- Include exact file paths in descriptions

## Path Conventions

Single project structure per plan.md:
- Source: `src/models/`, `src/services/`, `src/cli/`, `src/main.py`
- Tests: `tests/unit/`, `tests/integration/`, `tests/conftest.py`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

**Acceptance Criteria**:
- Project structure matches plan.md specification
- Virtual environment activated and dependencies installed
- All quality tools (pytest, mypy, black, ruff) configured and working
- Initial import structure validates with no errors

### Tasks

- [X] T001 [SETUP] Create directory structure: `src/models/`, `src/services/`, `src/cli/`, `tests/unit/`, `tests/integration/`
  - **Acceptance**: All directories exist and contain `__init__.py` files where appropriate
  - **Command**: `mkdir -p src/models src/services src/cli tests/unit tests/integration && touch src/__init__.py src/models/__init__.py src/services/__init__.py src/cli/__init__.py tests/__init__.py tests/unit/__init__.py tests/integration/__init__.py`

- [X] T002 [SETUP] Create virtual environment and install dependencies
  - **Acceptance**: `.venv/` directory exists, `python --version` shows 3.13+, pytest/mypy/black/ruff installed
  - **Files to create**: `requirements.txt` (empty for now - stdlib only), `requirements-dev.txt` (pytest, mypy, black, ruff, pytest-cov)
  - **Commands**: `python3.13 -m venv .venv && source .venv/bin/activate && pip install -r requirements-dev.txt`

- [X] T003 [P] [SETUP] Configure pyproject.toml with tool settings
  - **Acceptance**: File exists with black, ruff, mypy, pytest configurations matching Constitution standards
  - **File**: `pyproject.toml`
  - **Required sections**: `[tool.black]`, `[tool.ruff]`, `[tool.mypy]`, `[tool.pytest.ini_options]`
  - **mypy config**: `strict = true`, `python_version = "3.13"`
  - **black config**: `line-length = 100`, `target-version = ['py313']`
  - **pytest config**: `testpaths = ["tests"]`, `python_files = "test_*.py"`, `addopts = "-v --cov=src --cov-report=term-missing"`

- [X] T004 [P] [SETUP] Create .gitignore file
  - **Acceptance**: File exists with Python/venv/IDE ignores
  - **File**: `.gitignore`
  - **Must ignore**: `.venv/`, `__pycache__/`, `*.pyc`, `.pytest_cache/`, `.mypy_cache/`, `.coverage`, `htmlcov/`, `.DS_Store`, `*.egg-info/`

- [X] T005 [SETUP] Create tests/conftest.py with shared fixtures
  - **Acceptance**: File exists with TodoService fixture and sample Todo fixture
  - **File**: `tests/conftest.py`
  - **Fixtures**: `@pytest.fixture todo_service()` returns fresh TodoService instance, `@pytest.fixture sample_todo_data()` returns dict with valid todo data

---

## Phase 2: Model Layer (Foundational)

**Purpose**: Core data structures and custom exceptions that ALL other layers depend on

**⚠️ CRITICAL**: No service or CLI work can begin until this phase is complete

**Acceptance Criteria**:
- Todo dataclass implemented with all required fields
- All field validations working (title length, description length, non-empty title)
- Custom exception classes defined and importable
- 100% test coverage for model layer (simple, few edge cases)
- mypy strict mode passes with no errors

### Tests for Model Layer (RED PHASE) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T006 [P] [MODEL] RED: Write test_todo.py for Todo dataclass validation
  - **Acceptance**: Test file created with 8+ test cases, all tests FAIL (Todo not yet implemented)
  - **File**: `tests/unit/test_todo.py`
  - **Test cases**:
    - `test_create_valid_todo()`: Valid todo with all fields
    - `test_create_todo_with_empty_description()`: Description can be empty
    - `test_create_todo_with_whitespace_only_title_raises_error()`: Empty title after strip raises ValidationError
    - `test_create_todo_with_title_too_long_raises_error()`: 101 char title raises ValidationError
    - `test_create_todo_with_description_too_long_raises_error()`: 501 char description raises ValidationError
    - `test_todo_status_defaults_to_false()`: New todo has status=False (if using default)
    - `test_todo_equality()`: Two todos with same values are equal
    - `test_todo_repr()`: Todo has useful string representation
  - **Verification**: Run `pytest tests/unit/test_todo.py` → all tests MUST FAIL with "NameError: name 'Todo' is not defined" or similar

- [X] T007 [P] [MODEL] RED: Write test_exceptions.py for custom exceptions
  - **Acceptance**: Test file created with 4+ test cases, all tests FAIL (exceptions not yet defined)
  - **File**: `tests/unit/test_exceptions.py`
  - **Test cases**:
    - `test_validation_error_can_be_raised()`: Can raise and catch ValidationError
    - `test_invalid_id_error_inherits_from_validation_error()`: InvalidIDError is subclass of ValidationError
    - `test_todo_not_found_error_can_be_raised()`: Can raise and catch TodoNotFoundError
    - `test_exception_messages_preserved()`: Exception messages are preserved when raised
  - **Verification**: Run `pytest tests/unit/test_exceptions.py` → all tests MUST FAIL with import errors

### Implementation for Model Layer (GREEN PHASE)

- [X] T008 [P] [MODEL] GREEN: Implement custom exception classes in src/models/exceptions.py
  - **Acceptance**: All exception classes defined, test_exceptions.py passes, mypy validates
  - **File**: `src/models/exceptions.py`
  - **Classes to implement**:
    - `class ValidationError(Exception)`: Base validation exception with docstring
    - `class InvalidIDError(ValidationError)`: Invalid ID exception with docstring
    - `class TodoNotFoundError(Exception)`: Todo not found exception with docstring
  - **Type hints**: All classes properly typed
  - **Verification**: `pytest tests/unit/test_exceptions.py` → all tests PASS, `mypy src/models/exceptions.py` → no errors

- [X] T009 [MODEL] GREEN: Implement Todo dataclass in src/models/todo.py
  - **Acceptance**: Todo dataclass with validation, test_todo.py passes, mypy validates
  - **File**: `src/models/todo.py`
  - **Depends on**: T008 (needs exceptions.py)
  - **Fields**: `id: int`, `title: str`, `description: str`, `status: bool`, `created_at: datetime`
  - **Validation in `__post_init__`**:
    - Title: strip whitespace, check non-empty, check ≤ 100 chars, raise ValidationError if invalid
    - Description: check ≤ 500 chars, raise ValidationError if invalid
    - Store stripped title back to self.title
  - **Type hints**: All fields and methods fully typed
  - **Docstring**: Class and `__post_init__` method documented
  - **Verification**: `pytest tests/unit/test_todo.py` → all tests PASS, `mypy src/models/todo.py` → no errors

- [X] T010 [MODEL] Update src/models/__init__.py to export Todo and exceptions
  - **Acceptance**: Can import Todo, ValidationError, InvalidIDError, TodoNotFoundError from models package
  - **File**: `src/models/__init__.py`
  - **Exports**: `from .todo import Todo`, `from .exceptions import ValidationError, InvalidIDError, TodoNotFoundError`, `__all__ = ["Todo", "ValidationError", "InvalidIDError", "TodoNotFoundError"]`
  - **Verification**: `python -c "from src.models import Todo, ValidationError, InvalidIDError, TodoNotFoundError"` → no errors

**Checkpoint**: Model layer complete - all model tests pass, ready for service layer

---

## Phase 3: Service Layer (Business Logic)

**Purpose**: TodoService with in-memory storage and CRUD operations

**Acceptance Criteria**:
- TodoService class with dual storage (list + dict) implemented
- All 6 operations working: add, get_all, get_by_id, update, delete, toggle_status
- Sequential ID generation (starting at 1, never reused)
- All business logic validations in place
- 100% test coverage for service layer
- All error cases handled with custom exceptions

### Tests for Service Layer (RED PHASE) ⚠️

> **NOTE: Write these tests FIRST in order, ensure each group FAILS before implementing that operation**

- [X] T011 [SERVICE] RED: Write tests for TodoService initialization and add_todo()
  - **Acceptance**: Test file created with 5+ test cases for init and add, all tests FAIL
  - **File**: `tests/unit/test_todo_service.py`
  - **Test cases**:
    - `test_service_initializes_empty()`: New service has no todos, next_id = 1
    - `test_add_todo_creates_todo_with_id_1()`: First todo gets ID 1
    - `test_add_todo_increments_id()`: Second todo gets ID 2
    - `test_add_todo_sets_status_to_false()`: New todo has status=False
    - `test_add_todo_sets_created_at_timestamp()`: New todo has created_at set
    - `test_add_todo_with_empty_title_raises_validation_error()`: Empty title raises ValidationError
    - `test_add_todo_with_too_long_title_raises_validation_error()`: 101 char title raises ValidationError
    - `test_add_todo_returns_created_todo()`: add_todo returns the created Todo instance
  - **Verification**: Run `pytest tests/unit/test_todo_service.py::test_add*` → all tests MUST FAIL

- [X] T012 [SERVICE] RED: Write tests for TodoService.get_all_todos()
  - **Acceptance**: 3+ test cases added to test_todo_service.py, all new tests FAIL
  - **File**: `tests/unit/test_todo_service.py` (append to existing file)
  - **Test cases**:
    - `test_get_all_todos_returns_empty_list_when_no_todos()`: Empty service returns []
    - `test_get_all_todos_returns_all_todos()`: Returns all added todos
    - `test_get_all_todos_returns_in_creation_order()`: Returns todos oldest first
  - **Verification**: Run `pytest tests/unit/test_todo_service.py::test_get_all*` → all tests MUST FAIL

- [X] T013 [SERVICE] RED: Write tests for TodoService.get_todo_by_id()
  - **Acceptance**: 3+ test cases added, all new tests FAIL
  - **File**: `tests/unit/test_todo_service.py` (append)
  - **Test cases**:
    - `test_get_todo_by_id_returns_correct_todo()`: Returns todo with matching ID
    - `test_get_todo_by_id_raises_not_found_for_invalid_id()`: Non-existent ID raises TodoNotFoundError
    - `test_get_todo_by_id_raises_not_found_after_delete()`: Deleted todo ID raises TodoNotFoundError
  - **Verification**: Run `pytest tests/unit/test_todo_service.py::test_get_todo_by_id*` → all tests MUST FAIL

- [X] T014 [SERVICE] RED: Write tests for TodoService.update_todo()
  - **Acceptance**: 6+ test cases added, all new tests FAIL
  - **File**: `tests/unit/test_todo_service.py` (append)
  - **Test cases**:
    - `test_update_todo_updates_title_only()`: Can update title, description unchanged
    - `test_update_todo_updates_description_only()`: Can update description, title unchanged
    - `test_update_todo_updates_both_title_and_description()`: Can update both fields
    - `test_update_todo_raises_not_found_for_invalid_id()`: Invalid ID raises TodoNotFoundError
    - `test_update_todo_validates_new_title_length()`: Too long title raises ValidationError
    - `test_update_todo_returns_updated_todo()`: Returns updated Todo instance
  - **Verification**: Run `pytest tests/unit/test_todo_service.py::test_update*` → all tests MUST FAIL

- [X] T015 [SERVICE] RED: Write tests for TodoService.delete_todo()
  - **Acceptance**: 4+ test cases added, all new tests FAIL
  - **File**: `tests/unit/test_todo_service.py` (append)
  - **Test cases**:
    - `test_delete_todo_removes_from_list()`: Todo removed from get_all_todos()
    - `test_delete_todo_removes_from_dict()`: Todo removed from get_by_id lookup
    - `test_delete_todo_raises_not_found_for_invalid_id()`: Invalid ID raises TodoNotFoundError
    - `test_delete_todo_does_not_reuse_id()`: Next added todo gets ID after deleted one (not reused)
  - **Verification**: Run `pytest tests/unit/test_todo_service.py::test_delete*` → all tests MUST FAIL

- [X] T016 [SERVICE] RED: Write tests for TodoService.toggle_todo_status()
  - **Acceptance**: 3+ test cases added, all new tests FAIL
  - **File**: `tests/unit/test_todo_service.py` (append)
  - **Test cases**:
    - `test_toggle_status_changes_false_to_true()`: Incomplete → Complete
    - `test_toggle_status_changes_true_to_false()`: Complete → Incomplete
    - `test_toggle_status_raises_not_found_for_invalid_id()`: Invalid ID raises TodoNotFoundError
    - `test_toggle_status_returns_updated_todo()`: Returns updated Todo instance
  - **Verification**: Run `pytest tests/unit/test_todo_service.py::test_toggle*` → all tests MUST FAIL

### Implementation for Service Layer (GREEN PHASE)

- [X] T017 [SERVICE] GREEN: Implement TodoService initialization and add_todo() in src/services/todo_service.py
  - **Acceptance**: Tests T011 pass, mypy validates
  - **File**: `src/services/todo_service.py`
  - **Depends on**: T010 (needs models package)
  - **Implement**:
    - `__init__`: Initialize `_todos_list: list[Todo] = []`, `_todos_dict: dict[int, Todo] = {}`, `_next_id: int = 1`
    - `add_todo(title: str, description: str = "") -> Todo`: Create Todo with `_next_id`, current UTC timestamp, status=False; add to both list and dict; increment `_next_id`; return created todo
  - **Type hints**: All methods fully typed
  - **Docstrings**: Class and method documented
  - **Validation**: Re-validate title/description (defense in depth), raise ValidationError if invalid
  - **Verification**: `pytest tests/unit/test_todo_service.py::test_add* tests/unit/test_todo_service.py::test_service_initializes_empty` → all tests PASS

- [X] T018 [SERVICE] GREEN: Implement TodoService.get_all_todos()
  - **Acceptance**: Tests T012 pass
  - **File**: `src/services/todo_service.py` (append to existing file)
  - **Implement**: `get_all_todos() -> list[Todo]`: Return copy of `_todos_list` (prevents external modification)
  - **Verification**: `pytest tests/unit/test_todo_service.py::test_get_all*` → all tests PASS

- [X] T019 [SERVICE] GREEN: Implement TodoService.get_todo_by_id()
  - **Acceptance**: Tests T013 pass
  - **File**: `src/services/todo_service.py` (append)
  - **Implement**: `get_todo_by_id(todo_id: int) -> Todo`: Lookup in `_todos_dict`, raise TodoNotFoundError if not found
  - **Verification**: `pytest tests/unit/test_todo_service.py::test_get_todo_by_id*` → all tests PASS

- [X] T020 [SERVICE] GREEN: Implement TodoService.update_todo()
  - **Acceptance**: Tests T014 pass
  - **File**: `src/services/todo_service.py` (append)
  - **Implement**: `update_todo(todo_id: int, title: str | None = None, description: str | None = None) -> Todo`: Get todo by ID (raises if not found), validate new title/description if provided, update fields, return updated todo
  - **Note**: Update modifies the same Todo instance in both list and dict (shared reference)
  - **Verification**: `pytest tests/unit/test_todo_service.py::test_update*` → all tests PASS

- [X] T021 [SERVICE] GREEN: Implement TodoService.delete_todo()
  - **Acceptance**: Tests T015 pass
  - **File**: `src/services/todo_service.py` (append)
  - **Implement**: `delete_todo(todo_id: int) -> None`: Get todo by ID (raises if not found), remove from `_todos_list`, remove from `_todos_dict`, do NOT decrement `_next_id`
  - **Verification**: `pytest tests/unit/test_todo_service.py::test_delete*` → all tests PASS

- [X] T022 [SERVICE] GREEN: Implement TodoService.toggle_todo_status()
  - **Acceptance**: Tests T016 pass
  - **File**: `src/services/todo_service.py` (append)
  - **Implement**: `toggle_todo_status(todo_id: int) -> Todo`: Get todo by ID (raises if not found), toggle `status` field (`todo.status = not todo.status`), return updated todo
  - **Verification**: `pytest tests/unit/test_todo_service.py::test_toggle*` → all tests PASS

- [X] T023 [SERVICE] Update src/services/__init__.py to export TodoService
  - **Acceptance**: Can import TodoService from services package
  - **File**: `src/services/__init__.py`
  - **Exports**: `from .todo_service import TodoService`, `__all__ = ["TodoService"]`
  - **Verification**: `python -c "from src.services import TodoService"` → no errors

- [X] T024 [SERVICE] Run full service layer test suite and verify coverage
  - **Acceptance**: All service tests pass, coverage ≥ 95% for src/services/
  - **Verification**: `pytest tests/unit/test_todo_service.py --cov=src/services --cov-report=term-missing` → 100% pass rate, high coverage

**Checkpoint**: Service layer complete - all CRUD operations working, ready for CLI layer

---

## Phase 4: CLI Layer - Display Module

**Purpose**: Output formatting and display functions (no user input, just formatting)

**Acceptance Criteria**:
- TodoDisplay class with all formatting methods implemented
- Proper stdout/stderr usage (errors to stderr, success to stdout)
- Human-readable status formatting
- Clean, user-friendly output
- 100% test coverage for display module

### Tests for Display Module (RED PHASE) ⚠️

- [ ] T025 [CLI] RED: Write test_display.py for TodoDisplay formatting
  - **Acceptance**: Test file created with 8+ test cases, all tests FAIL
  - **File**: `tests/unit/test_display.py`
  - **Test cases**:
    - `test_format_status_true_returns_complete()`: status=True → "Complete"
    - `test_format_status_false_returns_incomplete()`: status=False → "Incomplete"
    - `test_format_todo_includes_all_fields()`: Formatted string includes ID, title, description, status, timestamp
    - `test_show_todos_with_empty_list_shows_message(capsys)`: Empty list shows "No todos" message
    - `test_show_todos_displays_all_todos(capsys)`: Multiple todos all displayed
    - `test_show_error_writes_to_stderr(capsys)`: Error message goes to stderr
    - `test_show_success_writes_to_stdout(capsys)`: Success message goes to stdout
    - `test_show_menu_displays_all_options(capsys)`: Menu shows all 6 options
  - **Note**: Use pytest's `capsys` fixture to capture stdout/stderr
  - **Verification**: Run `pytest tests/unit/test_display.py` → all tests MUST FAIL

### Implementation for Display Module (GREEN PHASE)

- [ ] T026 [CLI] GREEN: Implement TodoDisplay class in src/cli/display.py
  - **Acceptance**: All tests T025 pass, mypy validates
  - **File**: `src/cli/display.py`
  - **Depends on**: T010 (needs Todo model)
  - **Implement methods**:
    - `_format_status(status: bool) -> str`: Return "Complete" or "Incomplete"
    - `_format_todo(todo: Todo) -> str`: Return formatted string with all todo fields
    - `show_menu() -> None`: Print menu to stdout with 6 numbered options
    - `show_todos(todos: list[Todo]) -> None`: Print all todos or "No todos found" if empty
    - `show_todo(todo: Todo) -> None`: Print single todo details
    - `show_error(message: str) -> None`: Print error to stderr with "Error: " prefix
    - `show_success(message: str) -> None`: Print success to stdout
    - `show_goodbye() -> None`: Print goodbye message to stdout
  - **Type hints**: All methods fully typed
  - **Docstrings**: Class and public methods documented
  - **Use**: `import sys`, `print(..., file=sys.stderr)` for errors
  - **Verification**: `pytest tests/unit/test_display.py` → all tests PASS

- [ ] T027 [CLI] Update src/cli/__init__.py to export TodoDisplay
  - **Acceptance**: Can import TodoDisplay from cli package
  - **File**: `src/cli/__init__.py`
  - **Exports**: `from .display import TodoDisplay`, (menu will be added later), `__all__ = ["TodoDisplay"]`
  - **Verification**: `python -c "from src.cli import TodoDisplay"` → no errors

**Checkpoint**: Display module complete - ready for menu/input handling

---

## Phase 5: CLI Layer - Menu Module

**Purpose**: Interactive menu loop and user input handling

**Acceptance Criteria**:
- TodoMenu class with main loop and operation handlers
- Input validation for IDs, titles, descriptions
- Error handling with user-friendly messages
- Integration with TodoService and TodoDisplay
- Integration tests passing

### Tests for Menu Module (RED PHASE) ⚠️

- [ ] T028 [CLI] RED: Write integration tests for TodoMenu in tests/integration/test_cli_integration.py
  - **Acceptance**: Test file created with 6+ integration test cases, all tests FAIL
  - **File**: `tests/integration/test_cli_integration.py`
  - **Test cases** (use `monkeypatch` to mock input, `capsys` to capture output):
    - `test_add_todo_success()`: Mock input for add operation, verify todo added and success message
    - `test_view_all_empty()`: Mock input for view with no todos, verify "No todos" message
    - `test_view_all_with_todos()`: Add todos, mock input for view, verify all displayed
    - `test_update_todo_success()`: Add todo, mock input for update, verify updated
    - `test_delete_todo_success()`: Add todo, mock input for delete, verify removed
    - `test_toggle_status_success()`: Add todo, mock input for toggle, verify status changed
    - `test_invalid_menu_choice()`: Mock invalid menu choice, verify error message
    - `test_invalid_id_input()`: Mock non-numeric ID, verify error message
  - **Note**: These are integration tests - test full flow through menu → service → display
  - **Verification**: Run `pytest tests/integration/test_cli_integration.py` → all tests MUST FAIL

### Implementation for Menu Module (GREEN PHASE)

- [ ] T029 [CLI] GREEN: Implement TodoMenu class skeleton and initialization in src/cli/menu.py
  - **Acceptance**: Class defined with __init__, basic structure, imports work
  - **File**: `src/cli/menu.py`
  - **Depends on**: T023 (needs TodoService), T027 (needs TodoDisplay)
  - **Implement**:
    - `__init__(self, todo_service: TodoService) -> None`: Store service, create display instance
    - Class attributes: `_service: TodoService`, `_display: TodoDisplay`
  - **Type hints**: All attributes typed
  - **Docstring**: Class documented
  - **Verification**: `python -c "from src.cli.menu import TodoMenu; from src.services import TodoService; menu = TodoMenu(TodoService())"` → no errors

- [ ] T030 [CLI] GREEN: Implement input helper methods in TodoMenu
  - **Acceptance**: Input validation methods work, handle errors gracefully
  - **File**: `src/cli/menu.py` (append to existing file)
  - **Implement**:
    - `_get_menu_choice(self) -> int`: Show menu, get input, validate 1-6, return choice (loop until valid)
    - `_get_todo_id(self) -> int`: Prompt for ID, validate positive integer, raise InvalidIDError if invalid
    - `_get_title(self) -> str`: Prompt for title, strip, validate non-empty and ≤ 100 chars, raise ValidationError if invalid
    - `_get_description(self) -> str`: Prompt for description, validate ≤ 500 chars, raise ValidationError if invalid (empty OK)
  - **Error handling**: Catch ValueError for invalid int conversion, loop until valid input
  - **Verification**: Manual testing or unit tests for input helpers

- [ ] T031 [CLI] GREEN: Implement operation handler methods in TodoMenu
  - **Acceptance**: All 6 operation handlers implemented, call service methods correctly
  - **File**: `src/cli/menu.py` (append)
  - **Implement**:
    - `_handle_add_todo(self) -> None`: Get title/description, call service.add_todo(), show success or error
    - `_handle_view_all(self) -> None`: Call service.get_all_todos(), display results
    - `_handle_update_todo(self) -> None`: Get ID, get new title/description (optional), call service.update_todo(), show success or error
    - `_handle_delete_todo(self) -> None`: Get ID, call service.delete_todo(), show success or error
    - `_handle_toggle_status(self) -> None`: Get ID, call service.toggle_todo_status(), show success or error
  - **Error handling**: Wrap service calls in try/except, catch TodoNotFoundError and ValidationError, display via _display.show_error()
  - **Verification**: Integration tests should start passing

- [ ] T032 [CLI] GREEN: Implement main menu loop in TodoMenu.run()
  - **Acceptance**: Menu loop runs until exit, routes to correct handlers
  - **File**: `src/cli/menu.py` (append)
  - **Implement**:
    - `run(self) -> None`: Loop: get menu choice, match/case (or if/elif) to route to handlers, handle choice 6 (exit) by breaking loop and showing goodbye
  - **Use**: Python 3.10+ match statement for routing (or if/elif)
  - **Verification**: Integration tests T028 should pass

- [ ] T033 [CLI] Update src/cli/__init__.py to export TodoMenu
  - **Acceptance**: Can import TodoMenu from cli package
  - **File**: `src/cli/__init__.py`
  - **Exports**: Update `__all__` to include TodoMenu: `__all__ = ["TodoDisplay", "TodoMenu"]`
  - **Verification**: `python -c "from src.cli import TodoMenu, TodoDisplay"` → no errors

- [ ] T034 [CLI] Run integration test suite and verify all CLI tests pass
  - **Acceptance**: All integration tests pass
  - **Verification**: `pytest tests/integration/test_cli_integration.py -v` → 100% pass rate

**Checkpoint**: CLI layer complete - interactive menu working, ready for main entry point

---

## Phase 6: Main Entry Point

**Purpose**: Application entry point that ties everything together

**Acceptance Criteria**:
- main.py implemented with main() function
- Application can be run from command line
- End-to-end manual testing successful

### Implementation for Main Entry Point

- [ ] T035 [MAIN] Implement main entry point in src/main.py
  - **Acceptance**: File exists, can run application with `python -m src.main`
  - **File**: `src/main.py`
  - **Depends on**: T033 (needs CLI package)
  - **Implement**:
    ```python
    from src.services import TodoService
    from src.cli import TodoMenu

    def main() -> None:
        """Main entry point for the todo CLI application."""
        service = TodoService()
        menu = TodoMenu(service)
        menu.run()

    if __name__ == "__main__":
        main()
    ```
  - **Type hints**: main() properly typed
  - **Docstring**: Function documented
  - **Verification**: `python -m src.main` → application starts, menu displays, can exit cleanly

- [ ] T036 [MAIN] Manual end-to-end testing of full application
  - **Acceptance**: All 6 operations work correctly in live application
  - **Test plan**:
    1. Run `python -m src.main`
    2. Add a todo "Buy groceries" with description "Milk, eggs, bread"
    3. Add a todo "Call dentist" with no description
    4. View all todos → verify both displayed with correct IDs, status, timestamps
    5. Toggle status on todo ID 1 → verify marked complete
    6. Update todo ID 2 title to "Schedule dentist appointment"
    7. View all todos → verify updates reflected
    8. Delete todo ID 1
    9. View all todos → verify only todo ID 2 remains
    10. Exit application → verify clean exit with goodbye message
    11. Restart application → verify all todos gone (in-memory storage cleared)
  - **Verification**: All operations work as expected, no crashes, user-friendly messages

**Checkpoint**: Application complete and functional - ready for quality gates

---

## Phase 7: Quality Gates & Polish

**Purpose**: Ensure all Constitution quality standards are met

**Acceptance Criteria**:
- All tests pass (unit + integration)
- Code coverage ≥ 80% (target 90%+)
- mypy strict mode passes with zero errors
- black formatting applied
- ruff linting passes with zero warnings
- Documentation complete

### Quality Assurance Tasks

- [ ] T037 [P] [POLISH] Run full test suite and verify 100% pass rate
  - **Acceptance**: All tests pass, no failures or errors
  - **Verification**: `pytest -v` → all green, 0 failures

- [ ] T038 [P] [POLISH] Verify code coverage meets Constitution requirement (≥ 80%)
  - **Acceptance**: Coverage report shows ≥ 80% for src/ directory
  - **Verification**: `pytest --cov=src --cov-report=term-missing --cov-report=html` → check coverage percentage
  - **If below 80%**: Add missing tests to increase coverage

- [ ] T039 [P] [POLISH] Run mypy strict type checking and fix any errors
  - **Acceptance**: mypy reports 0 errors
  - **Verification**: `mypy src/ --strict` → "Success: no issues found"

- [ ] T040 [P] [POLISH] Run black formatter on all source code
  - **Acceptance**: All code formatted to black standards
  - **Verification**: `black src/ tests/` → "X files reformatted" or "All done!"

- [ ] T041 [P] [POLISH] Run ruff linter and fix any warnings
  - **Acceptance**: ruff reports 0 warnings
  - **Verification**: `ruff check src/ tests/` → no output (clean) or all issues fixed

- [ ] T042 [P] [POLISH] Create README.md with user documentation
  - **Acceptance**: README exists with installation, usage, features sections
  - **File**: `README.md` (repository root)
  - **Sections**:
    - Project title and description
    - Features list (6 operations)
    - Requirements (Python 3.13+, WSL 2)
    - Installation instructions (venv setup)
    - Usage instructions (how to run)
    - Important notes (data is in-memory only, lost on exit)
    - Future phases (Phase 2 persistence, etc.)

- [ ] T043 [P] [POLISH] Create quickstart guide for developers
  - **Acceptance**: Developer quickstart exists with setup and testing instructions
  - **File**: `specs/001-cli-todo-app/quickstart.md`
  - **Sections**:
    - Clone and setup
    - Install dependencies
    - Run tests
    - Run application
    - Code quality checks
    - Project structure overview

- [ ] T044 [POLISH] Final verification - all quality gates pass
  - **Acceptance**: Checklist of all quality gates completed
  - **Checklist**:
    - [ ] All tests pass (`pytest`)
    - [ ] Coverage ≥ 80% (`pytest --cov=src`)
    - [ ] Type checking clean (`mypy src/ --strict`)
    - [ ] Code formatted (`black --check src/ tests/`)
    - [ ] Linting clean (`ruff check src/ tests/`)
    - [ ] No security vulnerabilities (manual code review)
    - [ ] README.md complete
    - [ ] quickstart.md complete
  - **Verification**: All checkboxes checked

**Checkpoint**: Phase 1 complete - ready for commit and delivery

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - START HERE
- **Model Layer (Phase 2)**: Depends on Setup completion (T001-T005) - BLOCKS all other layers
- **Service Layer (Phase 3)**: Depends on Model Layer completion (T006-T010) - BLOCKS CLI layer
- **CLI Display (Phase 4)**: Depends on Model Layer completion (T010)
- **CLI Menu (Phase 5)**: Depends on Service Layer (T023) AND CLI Display (T027)
- **Main Entry (Phase 6)**: Depends on CLI Menu (T033)
- **Quality Gates (Phase 7)**: Depends on all implementation phases complete

### Critical Path (Sequential - Must Complete in Order)

1. **Setup** (T001-T005): Initialize project structure
2. **Model Layer Tests** (T006-T007): Write failing tests
3. **Model Layer Implementation** (T008-T010): Make tests pass
4. **Service Layer Tests** (T011-T016): Write failing tests for each operation
5. **Service Layer Implementation** (T017-T024): Make tests pass operation by operation
6. **CLI Display Tests** (T025): Write failing tests
7. **CLI Display Implementation** (T026-T027): Make tests pass
8. **CLI Menu Tests** (T028): Write failing integration tests
9. **CLI Menu Implementation** (T029-T034): Make tests pass
10. **Main Entry** (T035-T036): Wire everything together
11. **Quality Gates** (T037-T044): Verify all standards met

### Parallel Opportunities

**Within Setup Phase (T001-T005)**: T003 and T004 can run in parallel (different files)

**Within Model Tests (T006-T007)**: Can write both test files in parallel

**Within Model Implementation (T008-T010)**: T008 must complete first, then T009, then T010 (sequential)

**Within Service Tests (T011-T016)**: All test groups can be written in parallel (same file, different test functions)

**Within Service Implementation (T017-T024)**: Must implement in order (T017 first for init/add, then others can be sequential or parallel)

**Within Quality Gates (T037-T044)**: T037-T041 and T042-T043 can run in parallel, T044 must be last

### TDD Workflow for Each Layer

**Model Layer**:
1. T006, T007 (RED): Write tests → verify failures
2. T008, T009 (GREEN): Implement → verify tests pass
3. T010 (REFACTOR): Clean up, verify imports

**Service Layer** (repeat for each operation):
1. T011-T016 (RED): Write tests for operation → verify failures
2. T017-T022 (GREEN): Implement operation → verify tests pass
3. T023-T024 (REFACTOR): Clean up, verify coverage

**CLI Layer**:
1. T025, T028 (RED): Write tests → verify failures
2. T026-T027, T029-T033 (GREEN): Implement → verify tests pass
3. T034 (REFACTOR): Verify integration tests

---

## Implementation Strategy

### Recommended Approach: Sequential TDD by Layer

**Reason**: Ensures solid foundation before building next layer, aligns with TDD principles

1. **Complete Setup** (T001-T005): Get development environment ready
2. **Complete Model Layer** (T006-T010): Foundation for all other code
3. **Complete Service Layer** (T011-T024): Business logic working, fully tested
4. **Complete CLI Layer** (T025-T034): User interface working
5. **Complete Main Entry** (T035-T036): End-to-end validation
6. **Complete Quality Gates** (T037-T044): Ensure production-ready

### Checkpoints for Validation

- **After T005**: Verify project structure, run `pytest` (should find no tests yet)
- **After T010**: Verify model tests pass, coverage ~100% for models/
- **After T024**: Verify service tests pass, coverage ~100% for services/
- **After T034**: Verify integration tests pass, full CLI working
- **After T036**: Manual testing successful, application works end-to-end
- **After T044**: All quality gates pass, ready to commit

### Estimated Task Count

- **Setup**: 5 tasks
- **Model Layer**: 5 tasks (2 test + 2 impl + 1 export)
- **Service Layer**: 13 tasks (6 test + 6 impl + 1 export + 1 verify)
- **CLI Display**: 3 tasks (1 test + 1 impl + 1 export)
- **CLI Menu**: 7 tasks (1 test + 4 impl + 1 export + 1 verify)
- **Main Entry**: 2 tasks (1 impl + 1 manual test)
- **Quality Gates**: 8 tasks (5 checks + 2 docs + 1 final verify)

**Total**: 43 granular, testable tasks

---

## Notes

- **[P] tasks**: Can run in parallel (different files, no shared dependencies)
- **RED-GREEN-REFACTOR**: Strictly enforced - tests MUST fail before implementation
- **Verification steps**: Every task includes acceptance criteria and verification command
- **Type hints**: Required on all functions/methods (Constitution Principle II)
- **Docstrings**: Required on all public classes/functions (Constitution Principle V)
- **Coverage target**: Minimum 80%, aim for 90%+ (Constitution requirement)
- **mypy strict mode**: All code must pass (Constitution requirement)
- **Commit frequency**: After each task or logical group (e.g., after each operation is implemented and tested)

---

## Success Criteria Validation

After completing all tasks, verify these Constitution and Spec success criteria:

| Criterion | Validation Task | Expected Result |
|-----------|-----------------|-----------------|
| SC-001: Add todo < 10 seconds | T036 manual testing | User can add in < 10s |
| SC-002: View todos < 1 second | T036 manual testing with 100 todos | Response instant |
| SC-003: All operations succeed | T034, T036 | All operations work first try |
| SC-004: 100% invalid inputs caught | T037, T038 | All validation tests pass |
| SC-005: No crashes | T037, T036 | All error cases handled |
| SC-006: Distinguish complete/incomplete | T036 manual testing | Status clearly visible |
| SC-007: Chronological order | T012, T018 tests | get_all_todos returns oldest first |
| SC-008: Clean exit | T036 manual testing | No errors on exit |
| SC-009: Intuitive menu | T036 manual testing | No docs needed to use app |

All functional requirements (FR-001 through FR-022) are covered across the task list.

---

**Phase 1 Implementation**: READY TO BEGIN with `/sp.implement`
