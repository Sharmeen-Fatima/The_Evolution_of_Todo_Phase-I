"""Todo model with comprehensive validation."""

from dataclasses import dataclass
from datetime import datetime

from src.models.exceptions import ValidationError


@dataclass
class Todo:
    """
    Represents a single todo item.

    Attributes:
        id: Unique positive integer identifier
        title: Required task description (1-100 chars)
        description: Optional detailed description (0-500 chars)
        status: Completion status (True=complete, False=incomplete)
        created_at: UTC timestamp of creation
    """

    id: int
    title: str
    description: str
    status: bool
    created_at: datetime

    def __post_init__(self) -> None:
        """Validate todo fields after initialization."""
        # Strip and store title
        self.title = self.title.strip()

        # Validate title
        if not self.title:
            raise ValidationError("Title cannot be empty.")
        if len(self.title) > 100:
            raise ValidationError(
                f"Title must be 100 characters or less. "
                f"You entered {len(self.title)} characters."
            )

        # Validate description
        if len(self.description) > 500:
            raise ValidationError(
                f"Description must be 500 characters or less. "
                f"You entered {len(self.description)} characters."
            )
