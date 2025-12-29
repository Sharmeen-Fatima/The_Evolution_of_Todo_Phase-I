"""Pytest configuration and shared fixtures."""

from datetime import UTC, datetime

import pytest


@pytest.fixture
def sample_todo_data():
    """Provide sample valid todo data for testing."""
    return {
        "id": 1,
        "title": "Test Todo",
        "description": "Test Description",
        "status": False,
        "created_at": datetime.now(UTC),
    }
