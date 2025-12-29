"""Unit tests for custom exception classes."""

import pytest

from src.models.exceptions import InvalidIDError, TodoNotFoundError, ValidationError


def test_validation_error_can_be_raised() -> None:
    """Test that ValidationError can be raised and caught."""
    with pytest.raises(ValidationError, match="Test validation error"):
        raise ValidationError("Test validation error")


def test_invalid_id_error_inherits_from_validation_error() -> None:
    """Test that InvalidIDError is a subclass of ValidationError."""
    assert issubclass(InvalidIDError, ValidationError)


def test_invalid_id_error_can_be_raised() -> None:
    """Test that InvalidIDError can be raised and caught."""
    with pytest.raises(InvalidIDError, match="Invalid ID"):
        raise InvalidIDError("Invalid ID")


def test_todo_not_found_error_can_be_raised() -> None:
    """Test that TodoNotFoundError can be raised and caught."""
    with pytest.raises(TodoNotFoundError, match="Todo not found"):
        raise TodoNotFoundError("Todo not found")


def test_exception_messages_preserved() -> None:
    """Test that exception messages are preserved when raised."""
    message = "Custom error message"
    try:
        raise ValidationError(message)
    except ValidationError as e:
        assert str(e) == message
