"""TodoDisplay: Output formatting and display functions for the CLI."""

import sys

from src.models import Todo


class TodoDisplay:
    """Handles formatting and display of todos and messages.

    Responsibilities:
    - Format todos for display
    - Display todos (single or list)
    - Display menu options
    - Display error messages (to stderr)
    - Display success messages (to stdout)
    - Display goodbye message
    """

    def _format_status(self, status: bool) -> str:
        """Format status as human-readable string.

        Args:
            status: Boolean status (True = complete, False = incomplete)

        Returns:
            "Complete" or "Incomplete"
        """
        return "Complete" if status else "Incomplete"

    def _format_todo(self, todo: Todo) -> str:
        """Format a single todo for display.

        Args:
            todo: Todo to format

        Returns:
            Formatted string representation of todo with all fields
        """
        status_str = self._format_status(todo.status)
        timestamp_str = todo.created_at.strftime("%Y-%m-%d %H:%M:%S")

        return (
            f"[ID: {todo.id}] {todo.title}\n"
            f"  Description: {todo.description or '(none)'}\n"
            f"  Status: {status_str}\n"
            f"  Created: {timestamp_str}"
        )

    def show_menu(self) -> None:
        """Display the main menu options."""
        print("\n" + "=" * 50)
        print("TODO APPLICATION - MAIN MENU")
        print("=" * 50)
        print("1. Add a new todo")
        print("2. View all todos")
        print("3. Update a todo")
        print("4. Delete a todo")
        print("5. Toggle todo status (complete/incomplete)")
        print("6. Exit")
        print("=" * 50)

    def show_todos(self, todos: list[Todo]) -> None:
        """Display all todos in a formatted list.

        Args:
            todos: List of todos to display
        """
        if not todos:
            print("\nNo todos found. Your list is empty!")
            return

        print(f"\n{'=' * 50}")
        print(f"YOUR TODOS ({len(todos)} total)")
        print(f"{'=' * 50}\n")

        for todo in todos:
            print(self._format_todo(todo))
            print()  # Blank line between todos

    def show_todo(self, todo: Todo) -> None:
        """Display a single todo's details.

        Args:
            todo: Todo to display
        """
        print("\n" + "=" * 50)
        print("TODO DETAILS")
        print("=" * 50)
        print(self._format_todo(todo))
        print("=" * 50)

    def show_error(self, message: str) -> None:
        """Display an error message to stderr.

        Args:
            message: Error message to display
        """
        print(f"\n[ERROR] {message}\n", file=sys.stderr)

    def show_success(self, message: str) -> None:
        """Display a success message to stdout.

        Args:
            message: Success message to display
        """
        print(f"\n[SUCCESS] {message}\n")

    def show_goodbye(self) -> None:
        """Display goodbye message when exiting."""
        print("\n" + "=" * 50)
        print("Thank you for using the Todo Application!")
        print("Goodbye!")
        print("=" * 50 + "\n")
