# Safe Scheduling and Agent Reflection

This folder documents the final challenge added to the Study Planning Agent. The application detects study times that overlap, refuses to present a rejected plan as a valid result, and keeps the decision in SQLite.

## What changed

- `agent/schedule_conflicts.py` compares clock ranges. `Monday 14:00-16:00` and `Monday 15:00-17:00` conflict even though their labels differ.
- `ReflectionAgent` adds a `scheduling conflict` issue when those ranges overlap.
- `AgentCoordinator` saves the rejection and sets the planning request status to `ReflectionRejected`.
- `run.py` prints `PLAN ->` lines only when the verdict is `accepted`.

## Run the conflict demonstration

```powershell
python run.py --reset-db --schedule-conflict
python inspect_database.py
```

The terminal must show `REFLECTION -> REJECTED` and must not show `PLAN ->`. The database status must be `ReflectionRejected`, and `memory_events` must contain the conflict text. The candidate rows remain stored so the rejection can be inspected.

## Safe success path

```powershell
python run.py --reset-db
python -m unittest discover -s tests -v
```

A normal calendar still returns Monday and Tuesday slots. That plan is accepted and presented. The previous tests stay in the suite.
