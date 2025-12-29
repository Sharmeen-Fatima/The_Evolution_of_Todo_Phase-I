"""Custom exception classes for the todo application."""


class ValidationError(Exception):
    """Raised when input validation fails."""

    pass


class InvalidIDError(ValidationError):
    """Raised when an invalid ID is provided."""

    pass


class TodoNotFoundError(Exception):
    """Raised when a todo with the given ID is not found."""

    pass
