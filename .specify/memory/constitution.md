<!--
Sync Impact Report:
Version: 1.0.0 (Initial Constitution)
Modified Principles: N/A (new document)
Added Sections: Core Principles (5), Development Workflow, Phase 1 Constraints, Governance
Removed Sections: N/A
Templates Requiring Updates: ⚠ Pending (spec, plan, tasks templates to be generated)
Follow-up TODOs: None
-->

# Todo CLI Application Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)

All development MUST follow the strict workflow sequence:
1. Constitution → defines project principles and constraints
2. Spec → defines feature requirements and acceptance criteria
3. Plan → defines architecture decisions and implementation approach
4. Tasks → defines testable, granular work items
5. Implement → executes tasks following TDD methodology

**Rules:**
- No code may be written before spec, plan, and tasks are complete and approved
- Each phase must be completed and validated before moving to the next
- All changes must reference their originating spec/plan/task
- Deviations from this workflow require explicit documentation and justification

**Rationale:** Ensures clarity, reduces rework, maintains traceability, and enforces disciplined development.

### II. Python 3.13+ Standards

All code MUST use Python 3.13 or higher with modern Python idioms.

**Rules:**
- Use type hints for all function signatures and class attributes
- Leverage Python 3.13+ features (match statements, structural pattern matching, etc.) where appropriate
- Follow PEP 8 style guidelines strictly
- Use dataclasses for data structures with multiple attributes
- Prefer f-strings for string formatting
- No deprecated features or backwards-compatibility hacks

**Rationale:** Ensures code quality, maintainability, type safety, and leverages latest language capabilities.

### III. In-Memory Storage Only (Phase 1 Constraint)

Phase 1 application MUST store all data in memory only.

**Rules:**
- No file I/O for data persistence (configuration files allowed if needed)
- No database connections or external storage systems
- All todo data stored in Python data structures (lists, dictionaries)
- Data lifecycle: exists only during application runtime
- Application exit results in data loss (expected behavior for Phase 1)

**Rationale:** Simplifies Phase 1 implementation, focuses on core logic, establishes baseline for future persistence features.

### IV. CLI-First Interface

Application interaction MUST be exclusively through command-line interface.

**Rules:**
- Text-based input/output only
- Clear, user-friendly prompts and menus
- Descriptive error messages written to stderr
- Success output written to stdout
- Support both interactive menu mode and direct command mode (future enhancement)
- No GUI, web interface, or API endpoints in Phase 1

**Rationale:** Focused user experience, simple testing, clear scope boundaries, enables future interface expansion.

### V. Clean Code and Project Structure

Code MUST be readable, maintainable, and properly organized.

**Rules:**
- Project structure:
  ```
  /src
    /models      # Todo data models
    /services    # Business logic
    /cli         # CLI interface and commands
    main.py      # Application entry point
  /tests         # Test files mirroring src structure
  README.md
  requirements.txt
  ```
- Each module has single, clear responsibility
- Functions are small, focused, and testable (max 20-30 lines ideally)
- Use descriptive variable and function names (no abbreviations except common ones: id, num, etc.)
- Include docstrings for all public functions and classes
- Keep cyclomatic complexity low (max 10 per function)

**Rationale:** Maintainability, testability, onboarding ease, professional quality standards.

## Phase 1 Feature Requirements

### Todo Data Model

Each todo MUST contain:
- **id**: Unique integer identifier (auto-generated, sequential)
- **title**: String (required, max 100 characters)
- **description**: String (optional, max 500 characters)
- **status**: Boolean (True = complete, False = incomplete, default False)
- **created_at**: Timestamp (auto-generated at creation)

### Required Operations

Phase 1 MUST support these operations:
1. **Add Todo**: Create new todo with title and optional description
2. **View All Todos**: Display all todos with their details and status
3. **Update Todo**: Modify title and/or description of existing todo
4. **Delete Todo**: Remove todo by ID
5. **Toggle Status**: Mark todo as complete/incomplete by ID
6. **Exit**: Terminate application

### Operation Constraints

- All operations must validate input (non-empty titles, valid IDs, etc.)
- All operations must provide clear success/error feedback
- View operation must show todos in creation order (oldest first)
- Update and Delete operations must confirm todo existence before execution
- ID assignment must be monotonically increasing (never reuse deleted IDs in same session)

## Development Workflow

### Test-Driven Development (TDD)

**Mandatory Process:**
1. Write test cases for new functionality (Red phase)
2. Get user/stakeholder approval on test coverage
3. Run tests and verify failures
4. Implement minimum code to pass tests (Green phase)
5. Refactor for quality while keeping tests green (Refactor phase)
6. Repeat for next functionality

**Testing Requirements:**
- Unit tests for all business logic (models, services)
- Edge case coverage (empty inputs, invalid IDs, boundary conditions)
- pytest as testing framework
- Minimum 80% code coverage for src/ directory
- Tests must be fast (entire suite < 5 seconds)

### Code Quality Gates

Before any commit, code MUST pass:
- [ ] All tests passing
- [ ] Type checking with mypy (strict mode)
- [ ] Linting with ruff or flake8 (zero warnings)
- [ ] Code formatted with black
- [ ] No security vulnerabilities detected

### Development Environment

**Execution Environment:**
- All development and execution MUST occur in WSL 2 (Ubuntu)
- Python 3.13+ installed in WSL environment
- Use virtual environment (venv) for dependency isolation

**Prohibited:**
- No external frameworks (Django, Flask, FastAPI, etc.)
- No database systems (SQLite, PostgreSQL, MongoDB, etc.)
- No ORM libraries
- No heavy third-party dependencies (keep requirements.txt minimal)

**Allowed:**
- Standard library modules only for core functionality
- pytest for testing
- mypy for type checking
- black for formatting
- ruff/flake8 for linting

## Security and Error Handling

### Input Validation

All user input MUST be validated:
- Sanitize special characters to prevent injection (even though risk is minimal in CLI)
- Enforce length limits on title (100 chars) and description (500 chars)
- Validate ID format (must be positive integer)
- Reject empty required fields

### Error Handling

- Use custom exception classes for application-specific errors
- Never expose stack traces to end users
- Log errors to stderr with user-friendly messages
- Provide actionable error messages (e.g., "Todo ID 5 not found" not "KeyError: 5")
- Graceful degradation: errors should not crash application

## Governance

### Constitution Authority

This Constitution supersedes all other development practices and preferences. All code reviews, pull requests, and implementation decisions MUST verify compliance with these principles.

### Amendment Process

Constitution amendments require:
1. Documented rationale for change
2. Impact analysis on existing code/specs/plans/tasks
3. Stakeholder approval
4. Version increment following semantic versioning:
   - MAJOR: Backward-incompatible principle changes (e.g., removing TDD requirement)
   - MINOR: New principle additions or material expansions
   - PATCH: Clarifications, wording fixes, non-semantic refinements
5. Update to all dependent templates and documentation
6. Migration plan for existing code (if applicable)

### Compliance

- All specs MUST reference and align with Constitution principles
- All plans MUST validate against Constitution constraints
- All tasks MUST enforce Constitution standards
- All code reviews MUST check Constitutional compliance
- Violations must be documented and justified explicitly

### Phase Transition Rules

When moving from Phase 1 to future phases:
- Constitution MUST be amended to reflect new capabilities (e.g., persistence)
- Existing Phase 1 constraints may be relaxed but not removed (maintain backward compatibility)
- New principles must not contradict existing ones without explicit deprecation

**Version**: 1.0.0 | **Ratified**: 2025-12-29 | **Last Amended**: 2025-12-29
