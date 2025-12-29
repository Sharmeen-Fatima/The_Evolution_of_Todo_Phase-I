"""TodoMenu: Interactive menu and user input handling for the CLI."""

from src.cli.display import TodoDisplay
from src.models import TodoNotFoundError, ValidationError
from src.services import TodoService


class TodoMenu:
    """Interactive CLI menu for todo operations.

    Responsibilities:
    - Display menu and get user choice
    - Handle user input validation
    - Route to appropriate operations
    - Orchestrate TodoService and TodoDisplay
    """

    def __init__(self, todo_service: TodoService) -> None:
        """Initialize menu with a todo service.

        Args:
            todo_service: The TodoService instance to use for operations
        """
        self._service = todo_service
        self._display = TodoDisplay()

    def run(self) -> None:
        """Run the main menu loop until user exits.

        Handles menu display, user selection, and operation routing.
        """
        while True:
            choice = self._get_menu_choice()

            if choice == 1:
                self._handle_add_todo()
            elif choice == 2:
                self._handle_view_all()
            elif choice == 3:
                self._handle_update_todo()
            elif choice == 4:
                self._handle_delete_todo()
            elif choice == 5:
                self._handle_toggle_status()
            elif choice == 6:
                self._display.show_goodbye()
                break

    def _get_menu_choice(self) -> int:
        """Display menu and get user's choice (1-6).

        Returns:
            Valid menu choice (1-6)
        """
        while True:
            self._display.show_menu()
            try:
                choice = int(input("\nEnter your choice (1-6): "))
                if 1 <= choice <= 6:
                    return choice
                else:
                    self._display.show_error("Invalid choice. Please select a number from 1 to 6.")
            except ValueError:
                self._display.show_error("Invalid input. Please enter a number from 1 to 6.")

    def _get_todo_id(self) -> int:
        """Prompt for and validate a todo ID.

        Returns:
            Valid positive integer ID

        Raises:
            InvalidIDError: If input is not a positive integer (should be caught by caller)
        """
        while True:
            try:
                todo_id = int(input("Enter todo ID: "))
                if todo_id <= 0:
                    self._display.show_error("Todo ID must be a positive number.")
                    continue
                return todo_id
            except ValueError:
                self._display.show_error("Please enter a valid number for the todo ID.")

    def _get_title(self) -> str:
        """Prompt for and validate a todo title.

        Returns:
            Valid non-empty title (1-100 chars after strip)

        Raises:
            ValidationError: If title is invalid (should be caught by caller)
        """
        while True:
            title = input("Enter todo title: ").strip()
            if not title:
                self._display.show_error("Title cannot be empty.")
                continue
            if len(title) > 100:
                self._display.show_error(
                    f"Title must be 100 characters or less. You entered {len(title)} characters."
                )
                continue
            return title

    def _get_description(self) -> str:
        """Prompt for and validate a todo description.

        Returns:
            Valid description (0-500 chars, empty allowed)

        Raises:
            ValidationError: If description is invalid (should be caught by caller)
        """
        while True:
            description = input("Enter todo description (press Enter to skip): ")
            if len(description) > 500:
                self._display.show_error(
                    f"Description must be 500 characters or less. "
                    f"You entered {len(description)} characters."
                )
                continue
            return description

    def _handle_add_todo(self) -> None:
        """Prompt for and add a new todo."""
        try:
            title = self._get_title()
            description = self._get_description()

            todo = self._service.add_todo(title, description)
            self._display.show_success(f"Todo added successfully! (ID: {todo.id})")
            self._display.show_todo(todo)

        except ValidationError as e:
            self._display.show_error(str(e))

    def _handle_view_all(self) -> None:
        """Display all todos."""
        todos = self._service.get_all_todos()
        self._display.show_todos(todos)

    def _handle_update_todo(self) -> None:
        """Prompt for ID and update a todo."""
        try:
            todo_id = self._get_todo_id()

            print("\nLeave fields empty to keep current values:")
            title_input = input("Enter new title (or press Enter to skip): ").strip()
            description_input = input("Enter new description (or press Enter to skip): ")

            # Only update fields that were provided
            title = title_input if title_input else None
            description = (
                description_input if description_input or description_input == "" else None
            )

            # If neither field provided, don't update
            if title is None and description is None:
                self._display.show_error("No changes provided. Todo not updated.")
                return

            todo = self._service.update_todo(todo_id, title, description)
            self._display.show_success(f"Todo ID {todo_id} updated successfully!")
            self._display.show_todo(todo)

        except TodoNotFoundError as e:
            self._display.show_error(str(e))
        except ValidationError as e:
            self._display.show_error(str(e))

    def _handle_delete_todo(self) -> None:
        """Prompt for ID and delete a todo."""
        try:
            todo_id = self._get_todo_id()

            # Show the todo before deleting
            todo = self._service.get_todo_by_id(todo_id)
            self._display.show_todo(todo)

            confirm = input("\nAre you sure you want to delete this todo? (yes/no): ").lower()
            if confirm in ["yes", "y"]:
                self._service.delete_todo(todo_id)
                self._display.show_success(f"Todo ID {todo_id} deleted successfully!")
            else:
                print("Deletion cancelled.")

        except TodoNotFoundError as e:
            self._display.show_error(str(e))

    def _handle_toggle_status(self) -> None:
        """Prompt for ID and toggle a todo's status."""
        try:
            todo_id = self._get_todo_id()

            todo = self._service.toggle_todo_status(todo_id)
            status_str = "complete" if todo.status else "incomplete"
            self._display.show_success(f"Todo ID {todo_id} marked as {status_str}!")
            self._display.show_todo(todo)

        except TodoNotFoundError as e:
            self._display.show_error(str(e))
