from agent.states import AgentState  # Reuse the established request-state vocabulary.


class AgentCoordinator:  # Control planning first, followed by conditional reflection.
    def __init__(self, planning_agent, reflection_agent, memory):  # Inject role and memory dependencies.
        self.planning_agent = planning_agent  # Specialist responsible for generating a plan.
        self.reflection_agent = reflection_agent  # Specialist responsible for reviewing that plan.
        self.memory = memory  # Persist coordination outcomes through the existing memory port.
        self.last_verdict = "skipped"  # Start from the safe assumption that no plan is ready to present.

    def run(self, student, assignments):  # Execute one deterministic multi-agent workflow.
        print("COORDINATOR -> planning phase started")  # Mark the planning phase in the trace.
        plan = self.planning_agent.execute(student, assignments)  # Ask for a candidate result.
        state = self.planning_agent.orchestrator.state  # Read the actual terminal workflow state.
        if state != AgentState.COMPLETED:  # Never approve missing-input or failed requests.
            print(f"COORDINATOR -> reflection skipped because planning state is {state.value}")  # Explain.
            self.memory.append(f"Coordination stopped before reflection: {state.value}")  # Save evidence.
            self.last_verdict = "skipped"  # An unfinished workflow is not a valid schedule.
            return plan  # Preserve the original controlled result.
        print("COORDINATOR -> reflection phase started")  # Mark the second specialist phase.
        reflection = self.reflection_agent.review(assignments, plan)  # Inspect the candidate plan.
        for check in reflection.checks:  # Surface every successful check.
            print(f"REFLECTION CHECK -> {check}")  # Print check evidence.
        for issue in reflection.issues:  # Surface each discovered issue.
            print(f"REFLECTION ISSUE -> {issue}")  # Print rejection evidence.
        request_id = getattr(self.planning_agent.orchestrator, "request_id", None)  # Link the verdict to the saved request when one exists.
        if reflection.accepted:  # Accept a candidate with no issues.
            print("REFLECTION -> ACCEPTED")  # Make the decision visible.
            self.memory.append("Reflection accepted the generated study plan", request_id=request_id)  # Persist acceptance.
            self.last_verdict = "accepted"  # Allow the presentation layer to show this plan.
        else:  # Keep the candidate in storage, but do not call it a valid result.
            print("REFLECTION -> REJECTED")  # Make rejection visible to the caller.
            reason = "; ".join(reflection.issues)  # Keep every reason in one inspectable sentence.
            self.memory.append(  # Save all rejection reasons for later inspection.
                "Reflection rejected the generated study plan: " + reason,
                request_id=request_id,
            )  # Complete the persistent rejection event.
            repository = getattr(self.planning_agent.orchestrator, "repository", None)  # Use the existing persistence port when the workflow created a request.
            if repository is not None and request_id is not None:  # Record the verdict beside the planning request.
                repository.update_request_state(request_id, "ReflectionRejected")  # Change the saved status without deleting the plan rows.
            self.last_verdict = "rejected"  # Tell the presentation layer to hide the candidate plan.
        print("COORDINATOR -> completed")  # Mark the end of coordination.
        return plan  # Keep the existing StudyPlan return contract; inspect the verdict separately.
