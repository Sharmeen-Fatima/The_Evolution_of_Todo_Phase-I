"""Unit tests for Todo model."""

from datetime import UTC, datetime

import pytest

from src.models.exceptions import ValidationError
from src.models.todo import Todo


def test_create_valid_todo() -> None:
    """Test creating a valid todo with all fields."""
    created_at = datetime.now(UTC)
    todo = Todo(
        id=1,
        title="Buy groceries",
        description="Milk, eggs, bread",
        status=False,
        created_at=created_at,
    )
    assert todo.id == 1
    assert todo.title == "Buy groceries"
    assert todo.description == "Milk, eggs, bread"
    assert todo.status is False
    assert todo.created_at == created_at


def test_create_todo_with_empty_description() -> None:
    """Test that empty description is allowed."""
    todo = Todo(
        id=1,
        title="Call dentist",
        description="",
        status=False,
        created_at=datetime.now(UTC),
    )
    assert todo.description == ""


def test_create_todo_with_whitespace_only_title_raises_error() -> None:
    """Test that whitespace-only title raises ValidationError."""
    with pytest.raises(ValidationError, match="Title cannot be empty"):
        Todo(
            id=1,
            title="   ",
            description="Test",
            status=False,
            created_at=datetime.now(UTC),
        )


def test_create_todo_with_empty_title_raises_error() -> None:
    """Test that empty title raises ValidationError."""
    with pytest.raises(ValidationError, match="Title cannot be empty"):
        Todo(
            id=1,
            title="",
            description="Test",
            status=False,
            created_at=datetime.now(UTC),
        )


def test_create_todo_with_title_too_long_raises_error() -> None:
    """Test that title longer than 100 characters raises ValidationError."""
    long_title = "a" * 101
    with pytest.raises(ValidationError, match="Title must be 100 characters or less"):
        Todo(
            id=1,
            title=long_title,
            description="Test",
            status=False,
            created_at=datetime.now(UTC),
        )


def test_create_todo_with_description_too_long_raises_error() -> None:
    """Test that description longer than 500 characters raises ValidationError."""
    long_description = "a" * 501
    with pytest.raises(ValidationError, match="Description must be 500 characters or less"):
        Todo(
            id=1,
            title="Test",
            description=long_description,
            status=False,
            created_at=datetime.now(UTC),
        )


def test_todo_equality() -> None:
    """Test that two todos with same values are equal."""
    created_at = datetime.now(UTC)
    todo1 = Todo(
        id=1,
        title="Test",
        description="Desc",
        status=False,
        created_at=created_at,
    )
    todo2 = Todo(
        id=1,
        title="Test",
        description="Desc",
        status=False,
        created_at=created_at,
    )
    assert todo1 == todo2


def test_todo_repr() -> None:
    """Test that todo has useful string representation."""
    todo = Todo(
        id=1,
        title="Test",
        description="Desc",
        status=False,
        created_at=datetime.now(UTC),
    )
    repr_str = repr(todo)
    assert "Todo" in repr_str
    assert "id=1" in repr_str
    assert "title='Test'" in repr_str
