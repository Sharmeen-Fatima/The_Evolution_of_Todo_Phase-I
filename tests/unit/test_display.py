"""Unit tests for TodoDisplay class."""

from datetime import UTC, datetime

import pytest

from src.cli.display import TodoDisplay
from src.models import Todo


# T025: Tests for TodoDisplay formatting
def test_format_status_true_returns_complete() -> None:
    """Test that status=True formats as 'Complete'."""
    display = TodoDisplay()
    assert display._format_status(True) == "Complete"


def test_format_status_false_returns_incomplete() -> None:
    """Test that status=False formats as 'Incomplete'."""
    display = TodoDisplay()
    assert display._format_status(False) == "Incomplete"


def test_format_todo_includes_all_fields() -> None:
    """Test that formatted string includes ID, title, description, status, timestamp."""
    display = TodoDisplay()
    todo = Todo(
        id=1,
        title="Test Todo",
        description="Test description",
        status=False,
        created_at=datetime(2025, 12, 29, 10, 30, 0, tzinfo=UTC),
    )

    formatted = display._format_todo(todo)

    # Check that all key information is in the formatted string
    assert "1" in formatted  # ID
    assert "Test Todo" in formatted  # Title
    assert "Test description" in formatted  # Description
    assert "Incomplete" in formatted  # Status
    assert "2025" in formatted  # Year from timestamp


def test_show_todos_with_empty_list_shows_message(capsys: pytest.CaptureFixture[str]) -> None:
    """Test that empty list shows 'No todos' message."""
    display = TodoDisplay()
    display.show_todos([])

    captured = capsys.readouterr()
    assert "no todos" in captured.out.lower()


def test_show_todos_displays_all_todos(capsys: pytest.CaptureFixture[str]) -> None:
    """Test that multiple todos are all displayed."""
    display = TodoDisplay()
    todos = [
        Todo(
            id=1,
            title="First",
            description="First description",
            status=False,
            created_at=datetime.now(UTC),
        ),
        Todo(
            id=2,
            title="Second",
            description="Second description",
            status=True,
            created_at=datetime.now(UTC),
        ),
    ]

    display.show_todos(todos)
    captured = capsys.readouterr()

    assert "First" in captured.out
    assert "Second" in captured.out
    assert "Incomplete" in captured.out  # First todo
    assert "Complete" in captured.out  # Second todo


def test_show_error_writes_to_stderr(capsys: pytest.CaptureFixture[str]) -> None:
    """Test that error messages go to stderr."""
    display = TodoDisplay()
    display.show_error("Test error message")

    captured = capsys.readouterr()
    assert "Test error message" in captured.err
    assert "Error" in captured.err or "error" in captured.err.lower()


def test_show_success_writes_to_stdout(capsys: pytest.CaptureFixture[str]) -> None:
    """Test that success messages go to stdout."""
    display = TodoDisplay()
    display.show_success("Test success message")

    captured = capsys.readouterr()
    assert "Test success message" in captured.out


def test_show_menu_displays_all_options(capsys: pytest.CaptureFixture[str]) -> None:
    """Test that menu shows all 6 options."""
    display = TodoDisplay()
    display.show_menu()

    captured = capsys.readouterr()
    output = captured.out.lower()

    # Check for all menu options
    assert "add" in output or "create" in output
    assert "view" in output or "list" in output
    assert "update" in output or "edit" in output
    assert "delete" in output or "remove" in output
    assert "toggle" in output or "complete" in output or "status" in output
    assert "exit" in output or "quit" in output


def test_show_goodbye_displays_message(capsys: pytest.CaptureFixture[str]) -> None:
    """Test that goodbye message is displayed."""
    display = TodoDisplay()
    display.show_goodbye()

    captured = capsys.readouterr()
    assert len(captured.out) > 0  # Some message should be displayed
    assert "bye" in captured.out.lower() or "goodbye" in captured.out.lower()


def test_show_todo_displays_single_todo(capsys: pytest.CaptureFixture[str]) -> None:
    """Test that a single todo is displayed with all details."""
    display = TodoDisplay()
    todo = Todo(
        id=42,
        title="Single Todo",
        description="Description text",
        status=True,
        created_at=datetime(2025, 12, 29, 15, 0, 0, tzinfo=UTC),
    )

    display.show_todo(todo)
    captured = capsys.readouterr()

    assert "42" in captured.out
    assert "Single Todo" in captured.out
    assert "Description text" in captured.out
    assert "Complete" in captured.out
