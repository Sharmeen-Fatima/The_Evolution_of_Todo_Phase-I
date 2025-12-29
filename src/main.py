"""Main entry point for the todo CLI application."""

from src.cli import TodoMenu
from src.services import TodoService


def main() -> None:
    """Main entry point for the todo CLI application.

    Initializes the TodoService and starts the interactive menu loop.
    """
    service = TodoService()
    menu = TodoMenu(service)
    menu.run()


if __name__ == "__main__":
    main()
