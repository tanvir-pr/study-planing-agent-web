import io  # Capture the coordinator trace during the conflict scenario.
import tempfile  # Keep the conflict database away from the demonstration file.
import unittest  # Use the built-in test runner.
from contextlib import redirect_stdout  # Separate trace text from test assertions.
from datetime import date  # Build assignments with fixed deadlines.
from pathlib import Path  # Build a disposable database path.
from adapters.logging_calendar import LoggingCalendarDecorator  # Keep the Week 9 logging boundary.
from adapters.sqlite_database import connect, initialize_database  # Create and read the relational schema.
from adapters.sqlite_memory import SQLiteMemoryStore  # Persist the rejection in memory_events.
from adapters.sqlite_repository import SQLiteStudyRepository  # Persist the request status.
from agent.coordinator import AgentCoordinator  # Run planning and reflection together.
from agent.orchestrator import StudyPlanningOrchestrator  # Use the production workflow.
from agent.planner import Planner  # Use the production planner.
from agent.planning_agent import PlanningAgent  # Use the production planning role.
from agent.planning_policy import PlanningPolicy  # Use the tested two-hour rule.
from agent.reflection_agent import ReflectionAgent  # Use the production review role.
from agent.schedule_conflicts import find_schedule_conflicts  # Test the overlap rule directly.
from domain.models import Assignment, PlanItem, Student, StudyPlan  # Build review inputs.
from run import present_plan  # Check that a rejected plan is not printed as valid.


class ScheduleConflictUnitTests(unittest.TestCase):  # Check clock overlaps without a database.
    def test_different_labels_can_still_overlap(self):  # The old unique-text check misses this case.
        conflicts = find_schedule_conflicts(["Monday 14:00-16:00", "Monday 15:00-17:00"])  # Compare two different labels.
        self.assertEqual(["Monday 14:00-16:00 overlaps Monday 15:00-17:00"], conflicts)  # Require the pair to be named.

    def test_touching_slots_are_not_conflicts(self):  # A session may start when the previous one ends.
        conflicts = find_schedule_conflicts(["Monday 14:00-16:00", "Monday 16:00-18:00"])  # Place the ranges end to end.
        self.assertEqual([], conflicts)  # Touching endpoints are not an overlap.

    def test_reflection_rejects_overlapping_plan(self):  # The review role must block the conflicting candidate.
        student = Student(1, "Conflict Student")  # Own the candidate plan.
        first = Assignment(901, "Algorithms", date(2026, 12, 7), 2.0, 1)  # First requested assignment.
        second = Assignment(902, "Databases", date(2026, 12, 8), 2.0, 2)  # Second requested assignment.
        plan = StudyPlan(student)  # Build a complete but conflicting plan.
        plan.items.append(PlanItem(first, "Monday 14:00-16:00", 2.0))  # First session.
        plan.items.append(PlanItem(second, "Monday 15:00-17:00", 2.0))  # Overlapping second session.
        result = ReflectionAgent(PlanningPolicy()).review([first, second], plan)  # Review the candidate.
        self.assertFalse(result.accepted)  # Do not accept the conflict.
        self.assertIn("scheduling conflict Monday 14:00-16:00 overlaps Monday 15:00-17:00", result.issues)  # Keep the evidence.


class SafeSchedulingIntegrationTests(unittest.TestCase):  # Check presentation and SQLite together.
    def test_rejected_overlap_is_hidden_and_persisted(self):  # A conflict must not look like a valid result.
        with tempfile.TemporaryDirectory() as temp_directory:  # Isolate this database from the demo file.
            database_path = Path(temp_directory) / "conflict.db"  # Choose the disposable database.
            initialize_database(database_path)  # Create the Week 6 tables.
            policy = PlanningPolicy()  # Share one session rule.
            repository = SQLiteStudyRepository(database_path)  # Save the request and the candidate plan.
            memory = SQLiteMemoryStore(database_path)  # Save the rejection sentence.

            class OverlappingCalendar:  # Supply conflicting availability through the calendar port.
                def get_availability(self):  # Return two labels that overlap on Monday.
                    return ["Monday 14:00-16:00", "Monday 15:00-17:00"]  # Force the conflict scenario.

            orchestrator = StudyPlanningOrchestrator(  # Compose the real workflow.
                planner=Planner(policy=policy),
                calendar=LoggingCalendarDecorator(OverlappingCalendar()),
                memory=memory,
                repository=repository,
            )  # Finish the workflow dependencies.
            coordinator = AgentCoordinator(  # Add reflection after planning.
                PlanningAgent(orchestrator), ReflectionAgent(policy), memory
            )  # Finish the role dependencies.
            student = Student(1, "Alex Student")  # Use the familiar student.
            assignments = [  # Ask for two sessions so both conflicting slots are used.
                Assignment(911, "Algorithms", date(2026, 12, 7), 2.0, 1),
                Assignment(912, "Databases", date(2026, 12, 8), 2.0, 2),
            ]  # Finish the requested work.
            capture = io.StringIO()  # Hold the coordinator trace.
            with redirect_stdout(capture):  # Run without mixing the trace into the test runner.
                plan = coordinator.run(student, assignments)  # Plan and review the conflicting sessions.
            self.assertEqual("rejected", coordinator.last_verdict)  # Record that presentation is forbidden.
            self.assertEqual(2, len(plan.items))  # Keep the candidate available for inspection.
            presentation = io.StringIO()  # Hold what the user would see.
            with redirect_stdout(presentation):  # Exercise the same presentation rule as run.py.
                present_plan(plan, coordinator.last_verdict)  # Ask whether the candidate may be shown.
            shown = presentation.getvalue()  # Read the presentation text.
            self.assertNotIn("PLAN ->", shown)  # Do not present the rejected sessions as valid.
            self.assertIn("rejected plan was not presented", shown)  # Explain why the sessions are hidden.
            connection = connect(database_path)  # Read the persisted evidence.
            status = connection.execute(  # Read the final request status.
                "SELECT status FROM planning_requests ORDER BY request_id DESC LIMIT 1"
            ).fetchone()[0]  # Take the saved status text.
            reasons = connection.execute(  # Count the stored rejection explanation.
                "SELECT COUNT(*) FROM memory_events WHERE message LIKE '%scheduling conflict%'"
            ).fetchone()[0]  # Take the count.
            connection.close()  # Release the disposable database.
            self.assertEqual("ReflectionRejected", status)  # The request must no longer say it is a valid completion.
            self.assertEqual(1, reasons)  # The conflict text must survive in SQLite.
