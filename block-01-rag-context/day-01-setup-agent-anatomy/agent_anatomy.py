"""Day 1: Minimal Agent Anatomy demonstrating Pydantic schemas, stop rules, and error handling."""

from typing import Callable
from pydantic import BaseModel, Field


class AgentConfig(BaseModel):
    """Configuration for a minimal agent loop."""

    name: str = Field(..., min_length=1)
    max_steps: int = Field(default=5, ge=1, le=20)


class AgentState(BaseModel):
    """Tracks the agent's current step, goal, and execution history."""

    goal: str
    steps_taken: int = 0
    done: bool = False
    history: list[str] = Field(default_factory=list)


def run_agent_loop(
    config: AgentConfig,
    goal: str,
    step_fn: Callable[[AgentState], tuple[str, bool]],
) -> AgentState:
    """Execute a bounded agent loop until `done` is True or `max_steps` is reached."""
    state = AgentState(goal=goal)

    while not state.done and state.steps_taken < config.max_steps:
        state.steps_taken += 1
        try:
            observation, is_done = step_fn(state)
            state.history.append(f"Step {state.steps_taken}: {observation}")
            state.done = is_done
        except Exception as exc:
            state.history.append(f"Step {state.steps_taken} error: {exc}")
            break

    return state
