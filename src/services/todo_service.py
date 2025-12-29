"""TodoService: Business logic and in-memory storage for todos."""

from datetime import UTC, datetime

from src.models import Todo, TodoNotFoundError, ValidationError


class TodoService:
    """Service layer for managing todos in memory.

    Maintains dual storage (list for ordered iteration, dict for O(1) lookup)
    and provides CRUD operations for todo items.
    """

    def __init__(self) -> None:
        """Initialize empty todo storage and ID counter."""
        self._todos_list: list[Todo] = []
        self._todos_dict: dict[int, Todo] = {}
        self._next_id: int = 1

    def add_todo(self, title: str, description: str = "") -> Todo:
        """Create and store a new todo.

        Args:
            title: Todo title (1-100 chars, non-empty after strip)
            description: Todo description (0-500 chars, empty allowed)

        Returns:
            Created Todo instance with auto-generated ID and timestamp

        Raises:
            ValidationError: If title/description constraints violated
        """
        # Create todo with current ID and timestamp
        todo = Todo(
            id=self._next_id,
            title=title,
            description=description,
            status=False,
            created_at=datetime.now(UTC),
        )

        # Add to both storage structures
        self._todos_list.append(todo)
        self._todos_dict[todo.id] = todo

        # Increment ID counter (never reuse IDs)
        self._next_id += 1

        return todo

    def get_all_todos(self) -> list[Todo]:
        """Get all todos in creation order (oldest first).

        Returns:
            List of all todos (empty list if none exist)
        """
        return self._todos_list.copy()

    def get_todo_by_id(self, todo_id: int) -> Todo:
        """Get a specific todo by ID.

        Args:
            todo_id: ID of the todo to retrieve

        Returns:
            Todo instance

        Raises:
            TodoNotFoundError: If todo with ID doesn't exist
        """
        if todo_id not in self._todos_dict:
            raise TodoNotFoundError(f"Todo with ID {todo_id} not found")
        return self._todos_dict[todo_id]

    def update_todo(
        self, todo_id: int, title: str | None = None, description: str | None = None
    ) -> Todo:
        """Update a todo's title and/or description.

        Args:
            todo_id: ID of the todo to update
            title: New title (if provided, must meet validation constraints)
            description: New description (if provided, must be ≤ 500 chars)

        Returns:
            Updated Todo instance

        Raises:
            TodoNotFoundError: If todo with ID doesn't exist
            ValidationError: If new title/description invalid
        """
        # Get the todo (raises if not found)
        todo = self.get_todo_by_id(todo_id)

        # Update title if provided
        if title is not None:
            # Validate title (will be done by Todo.__setattr__ or manually)
            stripped_title = title.strip()
            if not stripped_title:
                raise ValidationError("Title cannot be empty.")
            if len(title) > 100:
                raise ValidationError(
                    f"Title must be 100 characters or less. You entered {len(title)} characters."
                )
            todo.title = stripped_title

        # Update description if provided
        if description is not None:
            if len(description) > 500:
                raise ValidationError(
                    f"Description must be 500 characters or less. "
                    f"You entered {len(description)} characters."
                )
            todo.description = description

        return todo

    def delete_todo(self, todo_id: int) -> None:
        """Delete a todo by ID.

        Args:
            todo_id: ID of the todo to delete

        Raises:
            TodoNotFoundError: If todo with ID doesn't exist
        """
        # Get the todo (raises if not found)
        todo = self.get_todo_by_id(todo_id)

        # Remove from both storage structures
        self._todos_list.remove(todo)
        del self._todos_dict[todo_id]

        # Note: _next_id is NOT decremented - IDs are never reused

    def toggle_todo_status(self, todo_id: int) -> Todo:
        """Toggle a todo's completion status (complete ↔ incomplete).

        Args:
            todo_id: ID of the todo to toggle

        Returns:
            Updated Todo instance with toggled status

        Raises:
            TodoNotFoundError: If todo with ID doesn't exist
        """
        # Get the todo (raises if not found)
        todo = self.get_todo_by_id(todo_id)

        # Toggle status
        todo.status = not todo.status

        return todo
