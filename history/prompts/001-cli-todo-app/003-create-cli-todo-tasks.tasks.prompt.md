---
id: 003
title: Create CLI Todo Tasks
stage: tasks
date: 2025-12-29
surface: agent
model: claude-sonnet-4-5
feature: 001-cli-todo-app
branch: 001-cli-todo-app
user: Computer Technology
command: /sp.tasks
labels: ["tasks", "tdd", "python", "cli", "phase-1"]
links:
  spec: specs/001-cli-todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-cli-todo-app/tasks.md
tests:
  - none (this generates tasks for future test creation)
---

## Prompt

/sp.tasks

Create a granular, testable task list for Phase 1 Python CLI Todo application.

Scope:
- In-memory CLI app, Python 3.13+, WSL 2
- Follow Constitution, Specification, and Plan strictly

Requirements:
1. Break down implementation into small tasks per module:
   - Model Layer (Todo dataclass, exceptions)
   - Service Layer (TodoService methods: add, update, delete, toggle, view)
   - CLI Layer (menu navigation, display formatting)
   - main.py entry point
2. Specify task dependencies and execution order
3. Provide acceptance criteria for each task
4. Include Red-phase test cases for TDD
5. Ensure all tasks are measurable and testable

Output:
- tasks.md with clear, ordered, granular tasks
- Ready for /sp.implement phase

## Response snapshot

Created comprehensive tasks.md with 43 granular tasks organized into 7 phases:

**Phase 1: Setup (5 tasks)**
- T001-T005: Project structure, venv, dependencies, pyproject.toml, .gitignore, conftest.py

**Phase 2: Model Layer (5 tasks)**
- T006-T007: RED phase - Write failing tests for Todo dataclass and exceptions
- T008-T010: GREEN phase - Implement exceptions, Todo dataclass, exports

**Phase 3: Service Layer (13 tasks)**
- T011-T016: RED phase - Write failing tests for each CRUD operation (add, get_all, get_by_id, update, delete, toggle)
- T017-T024: GREEN phase - Implement each operation sequentially, verify coverage

**Phase 4: CLI Display Module (3 tasks)**
- T025: RED phase - Write failing tests for TodoDisplay formatting
- T026-T027: GREEN phase - Implement display methods, exports

**Phase 5: CLI Menu Module (7 tasks)**
- T028: RED phase - Write failing integration tests for TodoMenu
- T029-T034: GREEN phase - Implement menu skeleton, input helpers, handlers, main loop, verify tests

**Phase 6: Main Entry Point (2 tasks)**
- T035: Implement main.py entry point
- T036: Manual end-to-end testing (11-step test plan)

**Phase 7: Quality Gates & Polish (8 tasks)**
- T037-T041: Run tests, coverage, mypy, black, ruff (all parallelizable)
- T042-T043: Create README.md and quickstart.md
- T044: Final verification checklist

**Key Features:**
- Strict TDD workflow: RED (tests fail) → GREEN (tests pass) → REFACTOR
- Clear dependencies: Setup → Model → Service → CLI → Main → QA
- Parallel opportunities marked with [P] tag
- Acceptance criteria for every task
- Verification commands for every task
- Maps to all 22 functional requirements from spec
- Validates all 9 success criteria from spec
- 100% Constitution compliance

**Critical Path:** Sequential by layer with checkpoints after each phase for validation.

## Outcome

- ✅ Impact: Phase 1 implementation roadmap complete with 43 testable tasks
- 🧪 Tests: No tests created yet (tasks define test creation as RED phase)
- 📁 Files: Created specs/001-cli-todo-app/tasks.md (3,700+ lines)
- 🔁 Next prompts: /sp.implement to execute tasks following TDD workflow
- 🧠 Reflection: Task granularity balances detail with practicality - each task is independently verifiable, has clear acceptance criteria, and includes specific verification commands. TDD workflow strictly enforced with RED/GREEN phases separated into distinct tasks.

## Evaluation notes (flywheel)

- Failure modes observed: None - template followed, all Constitution requirements met
- Graders run and results (PASS/FAIL):
  - Constitution compliance: PASS (all 5 principles validated)
  - Spec alignment: PASS (all 22 FRs covered, all 9 SCs mappable)
  - Plan alignment: PASS (follows layered architecture, module specs, testing strategy)
  - TDD enforcement: PASS (RED/GREEN phases explicit, verification required)
- Prompt variant (if applicable): Standard /sp.tasks command
- Next experiment (smallest change to try): Execute /sp.implement and validate TDD workflow effectiveness
