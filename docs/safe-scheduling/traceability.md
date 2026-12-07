# Safe Scheduling Traceability

| Requirement | Implementation | Verification | Evidence |
|---|---|---|---|
| Detect conflicting study times | `agent/schedule_conflicts.py`, `agent/reflection_agent.py` | `tests/test_safe_scheduling.py` | Overlapping Monday sessions are rejected |
| Do not present a rejected plan as valid | `run.present_plan`, `agent/coordinator.py` | Conflict integration test and `python run.py --reset-db --schedule-conflict` | No `PLAN ->` line after rejection |
| Keep the decision in SQLite | `planning_requests.status`, `memory_events` | `python inspect_database.py` | Status `ReflectionRejected` and the conflict sentence |
| Keep earlier behavior | Existing orchestrator and tests | `python -m unittest discover -s tests -v` | Previous 13 tests plus the new conflict tests |

```mermaid
sequenceDiagram
    actor Student
    participant Coordinator as AgentCoordinator
    participant Planner as StudyPlanningOrchestrator
    participant Review as ReflectionAgent
    participant Database as SQLite
    Student->>Coordinator: request weekly plan
    Coordinator->>Planner: generate candidate
    Planner->>Database: save candidate plan
    Coordinator->>Review: review slots
    Review-->>Coordinator: scheduling conflict
    Coordinator->>Database: status ReflectionRejected and memory event
    Coordinator-->>Student: rejection explained, plan not presented
```
