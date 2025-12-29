---
id: 001
title: Create Python CLI Todo Constitution
stage: constitution
date: 2025-12-29
surface: agent
model: claude-sonnet-4-5
feature: none
branch: master
user: Computer Technology
command: /sp.constitution
labels: ["constitution", "python", "cli", "phase-1", "sdd"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - N/A (documentation only)
---

## Prompt

/sp.constitution

Create a CONSTITUTION file for a Python command-line Todo application.

Scope:
- This constitution is ONLY for Phase 1.
- The application is a simple in-memory CLI Todo app.

Rules:
1. Follow spec-driven development strictly.
2. Workflow must be:
   Constitution → Spec → Plan → Tasks → Implement

3. Use Python 3.13+.
4. Store all todos in memory (no database, no files).
5. CLI-based interaction only.
6. Development and execution must be done inside WSL 2 (Ubuntu).

Todo Features (Required):
- Add todo (title, description)
- View all todos
- Update todo
- Delete todo
- Mark todo as complete / incomplete

Code & Structure Rules:
- Clean, readable Python code
- Proper project structure with /src folder
- Each todo must have a unique ID and status
- No external frameworks or databases allowed.

Output:
- Only the Constitution document
- Clear rules and constraints
- Written in professional markdown

## Response snapshot

Created comprehensive Constitution v1.0.0 for Python CLI Todo application with the following structure:

**Core Principles (5):**
I. Spec-Driven Development (NON-NEGOTIABLE) - Enforces Constitution→Spec→Plan→Tasks→Implement workflow
II. Python 3.13+ Standards - Type hints, modern idioms, PEP 8 compliance
III. In-Memory Storage Only (Phase 1 Constraint) - No persistence, runtime data only
IV. CLI-First Interface - Text-based I/O, clear prompts, no GUI
V. Clean Code and Project Structure - /src with models/services/cli, tests, max 20-30 line functions

**Additional Sections:**
- Phase 1 Feature Requirements: Todo data model (id, title, description, status, created_at) and 6 required operations
- Development Workflow: Mandatory TDD (Red-Green-Refactor), pytest, 80% coverage, <5s test suite
- Code Quality Gates: All tests pass, mypy strict, linting, black formatting
- Development Environment: WSL 2 Ubuntu, venv, minimal dependencies
- Security and Error Handling: Input validation, length limits, custom exceptions, user-friendly errors
- Governance: Amendment process, compliance rules, phase transition rules

## Outcome

- ✅ Impact: Constitution v1.0.0 ratified, establishes foundation for all future development
- 🧪 Tests: N/A (documentation artifact)
- 📁 Files: Created `.specify/memory/constitution.md` (226 lines)
- 🔁 Next prompts: `/sp.specify` to create feature specification, then `/sp.plan` for architecture
- 🧠 Reflection: Constitution successfully captures Phase 1 constraints (in-memory, CLI-only, Python 3.13+, TDD mandatory) while establishing governance for future phases

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A (initial constitution)
- Prompt variant (if applicable): Standard constitution creation
- Next experiment (smallest change to try): Validate constitution completeness by attempting to create spec and identifying any missing constraints
