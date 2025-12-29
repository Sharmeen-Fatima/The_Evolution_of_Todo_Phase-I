---
id: 002
title: Create CLI Todo Application Plan
stage: plan
date: 2025-12-29
surface: agent
model: claude-sonnet-4-5
feature: 001-cli-todo-app
branch: 001-cli-todo-app
user: Computer Technology
command: /sp.plan
labels: ["plan", "architecture", "cli", "todo", "python", "tdd"]
links:
  spec: specs/001-cli-todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-cli-todo-app/plan.md
  - specs/001-cli-todo-app/data-model.md
  - specs/001-cli-todo-app/quickstart.md
tests:
  - Constitution Check: PASS (all 5 principles validated)
  - Architecture validation: 3-layer design (models, services, CLI)
---

## Prompt

/sp.plan

Create a Phase 1 architectural plan for a Python CLI Todo app.

Scope:
- In-memory, CLI-based, Python 3.13+, WSL 2
- Follow Constitution and Specify strictly

Requirements:
1. Project structure:
   /src (models, services, cli), /tests, /docs
2. Data flow: sequential IDs, timestamps, status toggle, in-memory storage
3. Implementation: TDD (pytest), input validation, clear CLI prompts, separation of concerns
4. Constraints: no database/file, title max 100 chars, description max 500 chars

Output:
- plan.md with architecture, folder structure, module definitions, and data flow
- Ready for task breakdown and implementation

## Response snapshot

Created comprehensive implementation plan for `001-cli-todo-app` with complete architecture, design decisions, and development workflow.

**Plan Structure:**
- Main plan: `plan.md` (674 lines)
- Data model: `data-model.md` (407 lines)
- Quickstart: `quickstart.md` (556 lines)

**Architecture: 3-Layer Design**
1. Model Layer (models/): Todo dataclass, custom exceptions, validation
2. Service Layer (services/): TodoService with CRUD, ID generation, dual storage (list + dict)
3. CLI Layer (cli/): Menu (interaction), Display (formatting)

**Key Design Decisions (6 documented):**
1. Dual Storage (list + dict) - O(1) lookup + chronological ordering
2. Dataclass for Todo - Type safety, auto-generated methods
3. Sequential ID Generation - Simple counter, never reuse
4. Custom Exception Classes - TodoNotFoundError, ValidationError, InvalidIDError
5. Separate Display Module - Clean separation of concerns
6. Defense in Depth Validation - CLI + Service + Model layers

**Module Specifications (7 modules):**
- src/models/todo.py: Todo dataclass with __post_init__ validation
- src/models/exceptions.py: 3 custom exception classes
- src/services/todo_service.py: TodoService with 6 public methods (add, get_all, get_by_id, update, delete, toggle)
- src/cli/menu.py: TodoMenu interactive loop with input handling
- src/cli/display.py: TodoDisplay formatting and output
- src/main.py: Application entry point
- All modules fully specified with type hints, docstrings, error handling

**Testing Strategy:**
- Unit tests: Todo model, exceptions, service layer, display formatting
- Integration tests: End-to-end CLI flows
- Coverage requirement: ≥80%
- TDD workflow: Red-Green-Refactor for all implementations

**Constitution Check: ✅ PASS**
- Principle I (SDD): Constitution → Spec → Plan → Tasks → Implement workflow followed
- Principle II (Python 3.13+): Type hints, dataclasses, PEP 8, modern idioms
- Principle III (In-Memory): No DB, no file I/O, list + dict storage
- Principle IV (CLI-First): Interactive menu, text I/O, stderr/stdout separation
- Principle V (Clean Code): /src structure, 20-30 line functions, complexity ≤10, docstrings

**Development Workflow:**
- Phase 1: Setup (venv, deps, config)
- Phase 2: TDD Implementation (Model → Service → CLI → Integration)
- Phase 3: Quality Gates (pytest, mypy, black, ruff, coverage)
- Phase 4: Documentation (README, quickstart)

**Data Model:**
- Todo entity: id (int), title (str 1-100), description (str 0-500), status (bool), created_at (datetime)
- Validation: 3 layers (Model, Service, CLI)
- Storage: Dual structure (_todos_list, _todos_dict, _next_id counter)

**Quickstart Guide:**
- Prerequisites: WSL 2, Python 3.13+, pip, venv
- Setup: 7-step process (venv, deps, structure, config)
- TDD example: Red-Green-Refactor cycle for Todo model
- Commands: pytest, mypy, ruff, black
- Implementation order: Model → Service → CLI → Integration

**Error Handling:**
- 6 user-friendly error messages defined
- Exception hierarchy: ValidationError → InvalidIDError, TodoNotFoundError
- Graceful degradation: No crashes, menu continues after errors

## Outcome

- ✅ Impact: Complete architectural plan ready for task breakdown and implementation
- 🧪 Tests: Constitution Check passed all 5 principles, architecture validated
- 📁 Files: Created plan.md (674 lines), data-model.md (407 lines), quickstart.md (556 lines)
- 🔁 Next prompts: `/sp.tasks` to generate testable implementation tasks, then `/sp.implement` for TDD execution
- 🧠 Reflection: Plan successfully balances simplicity (Phase 1 constraints) with quality (TDD, type safety, separation of concerns). All Constitutional requirements satisfied. Design decisions documented with rationale and trade-offs. Ready to proceed with confidence.

## Evaluation notes (flywheel)

- Failure modes observed: None - plan completed without Constitutional violations
- Graders run and results (PASS/FAIL): Constitution Check - PASS (5/5 principles)
- Prompt variant (if applicable): Standard planning workflow with comprehensive documentation
- Next experiment (smallest change to try): Validate plan usability by generating tasks and identifying any missing architectural details
