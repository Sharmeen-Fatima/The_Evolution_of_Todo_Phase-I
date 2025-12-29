"""Integration tests for CLI menu and TodoService interaction."""

import pytest

from src.cli.menu import TodoMenu
from src.services import TodoService


# T028: Integration tests for TodoMenu
def test_add_todo_success(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Test adding a todo through the menu."""
    service = TodoService()
    menu = TodoMenu(service)

    # Mock inputs: menu choice (1 for add), title, description
    inputs = iter(["Test Todo", "Test Description"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu._handle_add_todo()
    captured = capsys.readouterr()

    # Verify todo was added
    todos = service.get_all_todos()
    assert len(todos) == 1
    assert todos[0].title == "Test Todo"
    assert todos[0].description == "Test Description"

    # Verify success message displayed
    assert "success" in captured.out.lower() or "added" in captured.out.lower()


def test_view_all_empty(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Test viewing all todos when list is empty."""
    service = TodoService()
    menu = TodoMenu(service)

    menu._handle_view_all()
    captured = capsys.readouterr()

    assert "no todos" in captured.out.lower() or "empty" in captured.out.lower()


def test_view_all_with_todos(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Test viewing all todos when todos exist."""
    service = TodoService()
    service.add_todo("First Todo", "First description")
    service.add_todo("Second Todo", "Second description")

    menu = TodoMenu(service)
    menu._handle_view_all()
    captured = capsys.readouterr()

    assert "First Todo" in captured.out
    assert "Second Todo" in captured.out


def test_update_todo_success(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Test updating a todo through the menu."""
    service = TodoService()
    todo = service.add_todo("Original", "Original description")

    menu = TodoMenu(service)

    # Mock inputs: ID, new title, new description
    inputs = iter(["1", "Updated Title", "Updated Description"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu._handle_update_todo()
    captured = capsys.readouterr()

    # Verify todo was updated
    updated_todo = service.get_todo_by_id(todo.id)
    assert updated_todo.title == "Updated Title"
    assert updated_todo.description == "Updated Description"

    # Verify success message
    assert "success" in captured.out.lower() or "updated" in captured.out.lower()


def test_delete_todo_success(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Test deleting a todo through the menu."""
    service = TodoService()
    service.add_todo("To Delete", "Will be deleted")

    menu = TodoMenu(service)

    # Mock inputs: ID and confirmation (yes)
    inputs = iter(["1", "yes"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu._handle_delete_todo()
    captured = capsys.readouterr()

    # Verify todo was deleted
    todos = service.get_all_todos()
    assert len(todos) == 0

    # Verify success message
    assert "success" in captured.out.lower() or "deleted" in captured.out.lower()


def test_toggle_status_success(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Test toggling todo status through the menu."""
    service = TodoService()
    todo = service.add_todo("Test", "")
    assert todo.status is False

    menu = TodoMenu(service)

    # Mock input: ID
    inputs = iter(["1"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu._handle_toggle_status()
    captured = capsys.readouterr()

    # Verify status was toggled
    updated_todo = service.get_todo_by_id(todo.id)
    assert updated_todo.status is True

    # Verify success message
    assert (
        "success" in captured.out.lower()
        or "toggled" in captured.out.lower()
        or "complete" in captured.out.lower()
    )


def test_invalid_menu_choice(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Test that invalid menu choice shows error."""
    service = TodoService()
    menu = TodoMenu(service)

    # Mock inputs: invalid choice (0), then valid choice (6 to exit)
    inputs = iter(["0", "6"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    choice = menu._get_menu_choice()

    # First call should handle error and loop, second should return 6
    # This test verifies the loop behavior indirectly
    assert choice in range(1, 7)


def test_invalid_id_input(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Test that non-numeric ID shows error and re-prompts."""
    service = TodoService()
    menu = TodoMenu(service)

    # Mock inputs: invalid ID (not a number), then valid ID
    inputs = iter(["abc", "1"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    # This should handle the invalid input and re-prompt
    todo_id = menu._get_todo_id()
    assert todo_id == 1


def test_handle_add_todo_with_validation_error(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Test that validation errors are caught and displayed."""
    service = TodoService()
    menu = TodoMenu(service)

    # Mock inputs: empty title (should fail), then valid inputs
    inputs = iter(["", "Valid Title", "Description"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu._handle_add_todo()
    captured = capsys.readouterr()

    # Verify error was shown
    assert "error" in captured.err.lower() or "error" in captured.out.lower()


def test_handle_update_with_todo_not_found(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Test that TodoNotFoundError is caught and displayed."""
    service = TodoService()
    menu = TodoMenu(service)

    # Mock inputs: non-existent ID
    inputs = iter(["999", "Title", "Description"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu._handle_update_todo()
    captured = capsys.readouterr()

    # Verify error was shown
    assert (
        "error" in captured.err.lower()
        or "not found" in captured.err.lower()
        or "error" in captured.out.lower()
    )
