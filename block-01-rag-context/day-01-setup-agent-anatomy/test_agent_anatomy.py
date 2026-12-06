"""Day 1: Unit tests for minimal agent anatomy."""

import pytest
from pydantic import ValidationError
from agent_anatomy import AgentConfig, AgentState, run_agent_loop


def test_agent_completes_within_max_steps():
    config = AgentConfig(name="day1-agent", max_steps=5)

    def mock_step(state: AgentState) -> tuple[str, bool]:
        if state.steps_taken >= 2:
            return ("Goal reached", True)
        return ("Thinking...", False)

    final_state = run_agent_loop(config, "Test goal", mock_step)
    assert final_state.done is True
    assert final_state.steps_taken == 2
    assert len(final_state.history) == 2


def test_agent_respects_max_steps_stop_rule():
    config = AgentConfig(name="bounded-agent", max_steps=3)

    def infinite_step(_state: AgentState) -> tuple[str, bool]:
        return ("Still working...", False)

    final_state = run_agent_loop(config, "Never-ending goal", infinite_step)
    assert final_state.done is False
    assert final_state.steps_taken == 3


def test_agent_handles_step_exception_gracefully():
    config = AgentConfig(name="resilient-agent", max_steps=5)

    def failing_step(_state: AgentState) -> tuple[str, bool]:
        raise RuntimeError("Simulated tool failure")

    final_state = run_agent_loop(config, "Fail safely", failing_step)
    assert final_state.done is False
    assert final_state.steps_taken == 1
    assert "Simulated tool failure" in final_state.history[0]


def test_config_rejects_invalid_max_steps():
    with pytest.raises(ValidationError):
        AgentConfig(name="bad-agent", max_steps=0)
