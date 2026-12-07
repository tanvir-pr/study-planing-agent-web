# Study Planning Agent

**Course:** Software Engineering and AI Agent Fundamentals  
**Course code:** GAINBAN-SZOFMEIN-1  
**Project type:** Semester laboratory project

## About This Repository

This repository contains the semester project and laboratory artefacts for the Software Engineering and AI Agent Fundamentals course.

The project is developed incrementally. Each laboratory adds software engineering documentation, models, source code, tests, or AI-agent-related components.

## Current Repository Structure

```text
study-planing-agent-web/
|-- README.md
|-- .gitignore
|-- __init__.py
|-- lab_agent.py
|-- run.py
|-- inspect_database.py
|-- evaluate_agent.py
|-- agent_memory.json
|-- agent_output.txt
|-- notes/
|   `-- week1.md
|-- db/
|   `-- schema.sql
|-- domain/
|   |-- __init__.py
|   `-- models.py
|-- ports/
|   |-- __init__.py
|   |-- calendar_port.py
|   |-- memory_store.py
|   `-- study_repository.py
|-- factories/
|   |-- __init__.py
|   `-- calendar_factory.py
|-- adapters/
|   |-- __init__.py
|   |-- fake_calendar.py
|   |-- logging_calendar.py
|   |-- sqlite_database.py
|   |-- sqlite_memory.py
|   `-- sqlite_repository.py
|-- agent/
|   |-- __init__.py
|   |-- states.py
|   |-- planner.py
|   |-- planning_policy.py
|   |-- planning_agent.py
|   |-- reflection_agent.py
|   |-- reflection_demo.py
|   |-- coordinator.py
|   |-- schedule_conflicts.py
|   `-- orchestrator.py
|-- tests/
|   |-- __init__.py
|   |-- test_planning_policy.py
|   |-- test_system_planning.py
|   |-- test_calendar_integration.py
|   |-- test_acceptance_workflows.py
|   |-- test_reflection_agent.py
|   |-- test_agent_coordination.py
|   `-- test_safe_scheduling.py
`-- docs/
    |-- stakeholders.md
    |-- requirements.md
    |-- user-stories.md
    |-- use-cases.md
    |-- models/
    |   |-- README.md
    |   |-- use-case-diagram.md
    |   |-- class-diagram.md
    |   |-- object-diagram.md
    |   |-- database-diagram.md
    |   `-- package-diagram.md
    |-- behavior/
    |   |-- README.md
    |   |-- activity-diagram.md
    |   |-- state-machine-diagram.md
    |   `-- sequence-diagram.md
    |-- architecture/
    |   |-- README.md
    |   |-- system-architecture.md
    |   |-- interfaces.md
    |   |-- agent-architecture.md
    |   `-- architecture-decisions.md
    |-- data-model/
    |   |-- README.md
    |   |-- conceptual-model.md
    |   |-- relational-schema.md
    |   |-- normalization.md
    |   |-- mapping.md
    |   `-- queries.md
    |-- safe-scheduling/
    |   |-- README.md
    |   |-- architecture.md
    |   `-- traceability.md
    |-- agent-integration/
    |   |-- README.md
    |   |-- architecture.md
    |   |-- sequence.md
    |   |-- patterns.md
    |   |-- traceability.md
    |   `-- testing.md
    |-- testing/
    |   |-- README.md
    |   |-- test-strategy.md
    |   |-- tdd-cycle.md
    |   |-- acceptance-scenarios.md
    |   `-- agent-evaluation.md
    |-- design-patterns/
    |   |-- README.md
    |   |-- solid-review.md
    |   |-- patterns.md
    |   |-- traceability.md
    |   `-- code-review-checklist.md
    `-- project-management/
        |-- README.md
        |-- product-backlog.md
        |-- sprint-plan.md
        |-- sprint-board.md
        |-- daily-scrum-log.md
        |-- definition-of-done.md
        |-- sprint-review.md
        |-- retrospective.md
        `-- xp-tdd-notes.md
```

## Week 1 - Git Collaboration and AI Agent Fundamentals

Week 1 introduces Git/GitHub collaboration and a deterministic mini-agent simulator.

Topics:
- repository and commit workflow
- task branches
- GitHub Issues
- Pull Requests
- autonomy
- tool use
- memory
- action

### Run the Week 1 Demo

```bash
python lab_agent.py
```

If your system uses `python3`:

```bash
python3 lab_agent.py
```

### Week 1 Output Files

- `lab_agent.py` - observe/decide/act logic
- `agent_memory.json` - persistent memory
- `agent_output.txt` - file-system action produced by the agent
- `notes/week1.md` - project artefact created/managed by the agent

## Week 2 - Requirements Engineering

Week 2 adds stakeholder analysis, functional and non-functional requirements, AI-agent boundaries, user stories, acceptance criteria, traceability, and a Mermaid use-case-style model. The artefacts are stored in `docs/`.

## Week 3 – UML Structural Modeling

Week 3 adds structural models and a small Python domain-model application. Mermaid sources are stored in `docs/models/`, and `app.py` implements the same Student, Assignment, StudyPlan, and PlanItem concepts shown in the diagrams.

## Week 4 - Behavioral Modeling

Week 4 adds an executable planning workflow and three behavioral views of the same use case: an activity-style flowchart, a native Mermaid state machine, and a native Mermaid sequence diagram. The sequence model includes an AI-agent-style component calling a calendar tool and handling both success and failure.

## Week 5 - Software Architecture

Week 5 refactors the behavioral prototype into a small modular architecture. The project separates domain concepts, orchestration, planning, external ports, and concrete adapters. Mermaid diagrams document the decomposition and dependency direction.

## Week 6 - Data Modeling and Persistence

Week 6 maps the Study Planning Agent domain model to a normalized relational schema and adds an executable SQLite persistence adapter. Students, assignments, plans and plan items are stored as business data. Planning-request state, memory events and calendar tool calls demonstrate persistence for agent workflows.

## Week 8 - Scrum Planning and Project Governance

- Planning artefacts: `docs/project-management/README.md` (index plus eight detailed Markdown files).
- Scope: Scrum planning and simulated iteration; no new production Python feature in Week 8.
- Sprint Goal: improve transparency, missing-deadline handling, and shareability.
- Selected: PB-01 (5 SP), PB-02 (3 SP), PB-03 (5 SP); 13 SP capacity.
- Final simulated board: 6 Done, 1 In Review, 1 In Progress; PB-03 is unfinished.
- Existing SQLite application remains the working technical baseline.

## Week 9 - SOLID Refactoring and Design Patterns

Week 9 refactors calendar-provider construction into `factories/calendar_factory.py` and adds tool-call logging through `adapters/logging_calendar.py`. `run.py` selects the configured provider, wraps it with `LoggingCalendarDecorator`, and injects the resulting `CalendarPort` into the existing orchestrator. The domain model, agent goal, and SQLite schema remain unchanged.

Documentation and engineering evidence: [`docs/design-patterns/README.md`](docs/design-patterns/README.md). The Week 9 branch is `week9-solid-patterns`; merge it into `main` after verifying success, controlled failure, missing-input, and persistence scenarios.

## Week 10 - Testing, TDD and AI-Agent Evaluation

Week 10 adds a separately tested two-hour planning policy, nine automated tests across four test scopes, acceptance checks for safe failure, and a four-scenario agent-evaluation report. See `docs/testing/README.md`.

Run from the project root:

```powershell
python -m unittest discover -s tests -v
python evaluate_agent.py
python run.py --reset-db
```

## Week 11 - Integrated AI-Agent Roles and Reflection

Week 11 adds specialized `PlanningAgent` and `ReflectionAgent` roles controlled by `AgentCoordinator` while preserving the tested Week 10 orchestrator, calendar boundary, SQLite persistence and PlanningPolicy. Reflection only runs after `Completed`; missing-input and failed requests skip review.

- Python files: `agent/planning_agent.py`, `agent/reflection_agent.py`, `agent/coordinator.py`, `agent/reflection_demo.py`.
- Tests: `tests/test_reflection_agent.py`, `tests/test_agent_coordination.py`.
- Documentation: `docs/agent-integration/README.md`.
- Verification: `python -m unittest discover -s tests -v` (13 passing tests).
- Runtime: `python run.py --reset-db` and `python inspect_database.py`.

## Safe Scheduling and Agent Reflection

The final challenge detects study times that overlap and stops a rejected plan from being shown as a valid result. Conflict evidence stays in SQLite. See `docs/safe-scheduling/README.md`.

```powershell
python run.py --reset-db --schedule-conflict
python inspect_database.py
python -m unittest discover -s tests -v
```

## Development Workflow

The project uses `main` as the stable integrated branch.

For each task or laboratory:

```text
main
  -> create a task branch
  -> make and review changes
  -> git add / git commit
  -> git push
  -> Pull Request
  -> merge into main
  -> git switch main
  -> git pull
```

Do not begin a new laboratory from an old task branch.

## Application Status

The executable `lab_agent.py` application is unchanged from Week 1. Week 2 changes the specification and project documentation, not the implementation.

## Current Project Status

- Week 1: completed - Git workflow and introductory agent simulator
- Week 2: completed - requirements engineering and use-case modeling
- Week 3: completed - structural models and Python domain model
- Week 4: completed - behavioral models and executable agent workflow
- Week 5: completed - architectural decomposition and interfaces
- Week 6: completed - conceptual data model, relational design, normalization and SQLite persistence
- Week 7: completed - coding standards, code review, branching and traceability
- Week 8: completed - Scrum sprint planning, Product Backlog, Sprint Board, simulated Daily Scrum, Sprint Review, Retrospective, and XP/TDD overview
- Week 9: completed - SOLID refactoring, Factory/Adapter/Decorator design patterns, and regression verification
- Week 10: completed - automated testing, TDD, and agent evaluation
- Week 11: completed - agent planning, memory, reflection, coordination and Mermaid documentation
- Final challenge: completed - safe scheduling conflict detection, rejected plans are not presented, and the decision is stored in SQLite

## Course

Software Engineering and AI Agent Fundamentals  
GAINBAN-SZOFMEIN-1
