# Day 1 (Dec 5, 2026): Dev Setup & Agent Anatomy

## 📚 Resources Completed
- **AI Engineering from Scratch:** Phase 00 (Setup & Tooling) — `uv`, `.env`, `pytest`, Pydantic, and Python project structure.
- **Stanford CS329Z Lecture 1:** *What Are AI Agents?* — Core agent loop: **Perception → Reasoning → Action → Environment → Feedback**.

## 🧠 Key Takeaways
1. **Agent Anatomy:** An AI agent is not just an LLM call; it is a `while` loop that observes state, calls an LLM to decide the next action, executes a tool, and feeds the result back until a stop condition is met (`done` or `max_steps`).
2. **Non-Negotiable Python Foundations:**
   - **Pydantic** for strict input/output schemas.
   - **`while` + stop rules** to prevent infinite loops and runaway API costs.
   - **`try/except`** for graceful handling of tool/API failures.
   - **`pytest` assertions** to verify behavior before shipping.

## 🧪 Verification
Run the Day 1 tests locally:
```bash
pytest test_agent_anatomy.py -v
```
