"""Unit tests for TodoService class."""

from datetime import datetime

import pytest

from src.models import Todo, TodoNotFoundError, ValidationError
from src.services.todo_service import TodoService


# T011: Tests for TodoService initialization and add_todo()
def test_service_initializes_empty() -> None:
    """Test that a new service has no todos and next_id = 1."""
    service = TodoService()
    assert len(service.get_all_todos()) == 0
    # We can't directly access _next_id, so we'll verify by adding a todo
    todo = service.add_todo("Test", "")
    assert todo.id == 1


def test_add_todo_creates_todo_with_id_1() -> None:
    """Test that the first todo gets ID 1."""
    service = TodoService()
    todo = service.add_todo("First todo", "Description")
    assert todo.id == 1
    assert todo.title == "First todo"
    assert todo.description == "Description"


def test_add_todo_increments_id() -> None:
    """Test that second todo gets ID 2."""
    service = TodoService()
    todo1 = service.add_todo("First", "")
    todo2 = service.add_todo("Second", "")
    assert todo1.id == 1
    assert todo2.id == 2


def test_add_todo_sets_status_to_false() -> None:
    """Test that new todos have status=False."""
    service = TodoService()
    todo = service.add_todo("Test", "")
    assert todo.status is False


def test_add_todo_sets_created_at_timestamp() -> None:
    """Test that new todos have created_at timestamp."""
    service = TodoService()
    todo = service.add_todo("Test", "")
    assert isinstance(todo.created_at, datetime)


def test_add_todo_with_empty_title_raises_validation_error() -> None:
    """Test that empty title raises ValidationError."""
    service = TodoService()
    with pytest.raises(ValidationError):
        service.add_todo("", "Description")


def test_add_todo_with_whitespace_only_title_raises_validation_error() -> None:
    """Test that whitespace-only title raises ValidationError."""
    service = TodoService()
    with pytest.raises(ValidationError):
        service.add_todo("   ", "Description")


def test_add_todo_with_too_long_title_raises_validation_error() -> None:
    """Test that 101 char title raises ValidationError."""
    service = TodoService()
    long_title = "a" * 101
    with pytest.raises(ValidationError):
        service.add_todo(long_title, "")


def test_add_todo_returns_created_todo() -> None:
    """Test that add_todo returns the created Todo instance."""
    service = TodoService()
    todo = service.add_todo("Test", "Description")
    assert isinstance(todo, Todo)
    assert todo.title == "Test"
    assert todo.description == "Description"


# T012: Tests for TodoService.get_all_todos()
def test_get_all_todos_returns_empty_list_when_no_todos() -> None:
    """Test that empty service returns []."""
    service = TodoService()
    todos = service.get_all_todos()
    assert todos == []
    assert isinstance(todos, list)


def test_get_all_todos_returns_all_todos() -> None:
    """Test that get_all_todos returns all added todos."""
    service = TodoService()
    todo1 = service.add_todo("First", "")
    todo2 = service.add_todo("Second", "")
    todo3 = service.add_todo("Third", "")

    todos = service.get_all_todos()
    assert len(todos) == 3
    assert todo1 in todos
    assert todo2 in todos
    assert todo3 in todos


def test_get_all_todos_returns_in_creation_order() -> None:
    """Test that todos are returned oldest first."""
    service = TodoService()
    todo1 = service.add_todo("First", "")
    todo2 = service.add_todo("Second", "")
    todo3 = service.add_todo("Third", "")

    todos = service.get_all_todos()
    assert todos[0].id == todo1.id
    assert todos[1].id == todo2.id
    assert todos[2].id == todo3.id


# T013: Tests for TodoService.get_todo_by_id()
def test_get_todo_by_id_returns_correct_todo() -> None:
    """Test that get_todo_by_id returns todo with matching ID."""
    service = TodoService()
    service.add_todo("First", "")
    todo2 = service.add_todo("Second", "")

    retrieved = service.get_todo_by_id(2)
    assert retrieved.id == todo2.id
    assert retrieved.title == "Second"


def test_get_todo_by_id_raises_not_found_for_invalid_id() -> None:
    """Test that non-existent ID raises TodoNotFoundError."""
    service = TodoService()
    service.add_todo("Test", "")

    with pytest.raises(TodoNotFoundError):
        service.get_todo_by_id(999)


def test_get_todo_by_id_raises_not_found_after_delete() -> None:
    """Test that deleted todo ID raises TodoNotFoundError."""
    service = TodoService()
    todo = service.add_todo("Test", "")
    service.delete_todo(todo.id)

    with pytest.raises(TodoNotFoundError):
        service.get_todo_by_id(todo.id)


# T014: Tests for TodoService.update_todo()
def test_update_todo_updates_title_only() -> None:
    """Test that update can change title only."""
    service = TodoService()
    todo = service.add_todo("Original", "Original description")

    updated = service.update_todo(todo.id, title="Updated")
    assert updated.title == "Updated"
    assert updated.description == "Original description"


def test_update_todo_updates_description_only() -> None:
    """Test that update can change description only."""
    service = TodoService()
    todo = service.add_todo("Original", "Original description")

    updated = service.update_todo(todo.id, description="Updated description")
    assert updated.title == "Original"
    assert updated.description == "Updated description"


def test_update_todo_updates_both_title_and_description() -> None:
    """Test that update can change both fields."""
    service = TodoService()
    todo = service.add_todo("Original", "Original description")

    updated = service.update_todo(todo.id, title="New title", description="New description")
    assert updated.title == "New title"
    assert updated.description == "New description"


def test_update_todo_raises_not_found_for_invalid_id() -> None:
    """Test that invalid ID raises TodoNotFoundError."""
    service = TodoService()

    with pytest.raises(TodoNotFoundError):
        service.update_todo(999, title="Test")


def test_update_todo_validates_new_title_length() -> None:
    """Test that too long title raises ValidationError."""
    service = TodoService()
    todo = service.add_todo("Original", "")
    long_title = "a" * 101

    with pytest.raises(ValidationError):
        service.update_todo(todo.id, title=long_title)


def test_update_todo_returns_updated_todo() -> None:
    """Test that update_todo returns updated Todo instance."""
    service = TodoService()
    todo = service.add_todo("Original", "")

    updated = service.update_todo(todo.id, title="Updated")
    assert isinstance(updated, Todo)
    assert updated.id == todo.id


# T015: Tests for TodoService.delete_todo()
def test_delete_todo_removes_from_list() -> None:
    """Test that todo is removed from get_all_todos()."""
    service = TodoService()
    todo1 = service.add_todo("First", "")
    todo2 = service.add_todo("Second", "")

    service.delete_todo(todo1.id)
    todos = service.get_all_todos()

    assert len(todos) == 1
    assert todo2 in todos
    assert todo1 not in todos


def test_delete_todo_removes_from_dict() -> None:
    """Test that todo is removed from get_by_id lookup."""
    service = TodoService()
    todo = service.add_todo("Test", "")

    service.delete_todo(todo.id)

    with pytest.raises(TodoNotFoundError):
        service.get_todo_by_id(todo.id)


def test_delete_todo_raises_not_found_for_invalid_id() -> None:
    """Test that invalid ID raises TodoNotFoundError."""
    service = TodoService()

    with pytest.raises(TodoNotFoundError):
        service.delete_todo(999)


def test_delete_todo_does_not_reuse_id() -> None:
    """Test that next added todo gets ID after deleted one (not reused)."""
    service = TodoService()
    todo1 = service.add_todo("First", "")  # ID 1
    service.add_todo("Second", "")  # ID 2
    service.delete_todo(todo1.id)  # Delete ID 1

    todo3 = service.add_todo("Third", "")  # Should get ID 3, not 1
    assert todo3.id == 3


# T016: Tests for TodoService.toggle_todo_status()
def test_toggle_status_changes_false_to_true() -> None:
    """Test that toggle changes incomplete to complete."""
    service = TodoService()
    todo = service.add_todo("Test", "")
    assert todo.status is False

    updated = service.toggle_todo_status(todo.id)
    assert updated.status is True


def test_toggle_status_changes_true_to_false() -> None:
    """Test that toggle changes complete to incomplete."""
    service = TodoService()
    todo = service.add_todo("Test", "")
    service.toggle_todo_status(todo.id)  # Make it True

    updated = service.toggle_todo_status(todo.id)  # Toggle back
    assert updated.status is False


def test_toggle_status_raises_not_found_for_invalid_id() -> None:
    """Test that invalid ID raises TodoNotFoundError."""
    service = TodoService()

    with pytest.raises(TodoNotFoundError):
        service.toggle_todo_status(999)


def test_toggle_status_returns_updated_todo() -> None:
    """Test that toggle_status returns updated Todo instance."""
    service = TodoService()
    todo = service.add_todo("Test", "")

    updated = service.toggle_todo_status(todo.id)
    assert isinstance(updated, Todo)
    assert updated.id == todo.id
