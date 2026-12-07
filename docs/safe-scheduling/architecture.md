# Safe Scheduling Architecture

Reflection stays outside the planner. The planner may still build a candidate. The coordinator decides whether that candidate may be shown.

```mermaid
flowchart TD
    runPy["run.py"] --> factory["CalendarAdapterFactory"]
    factory --> calendar["FakeCalendarAdapter"]
    calendar --> decorator["LoggingCalendarDecorator"]
    decorator --> orchestrator["StudyPlanningOrchestrator"]
    orchestrator --> planner["Planner"]
    orchestrator --> sqlite["SQLite tables"]
    orchestrator --> coordinator["AgentCoordinator"]
    coordinator --> reflection["ReflectionAgent"]
    reflection --> conflicts["schedule_conflicts"]
    coordinator --> sqlite
    coordinator --> present["present_plan"]
```

## Decision

- Overlapping clock times add a `scheduling conflict` issue.
- An accepted verdict prints the plan.
- A rejected verdict prints an explanation and does not print `PLAN ->` lines.
- `planning_requests.status` becomes `ReflectionRejected`.
- The rejection sentence is inserted into `memory_events`.
- `study_plans` and `plan_items` keep the candidate so the evidence is not deleted.
