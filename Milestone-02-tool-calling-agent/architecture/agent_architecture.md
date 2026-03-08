# Agent Architecture

This system demonstrates a simple AI agent capable of using external tools.

---

# System Flow

User Input
↓
Agent receives question
↓
Agent determines which tool to use
↓
Tool executes task
↓
Result returned to agent
↓
Agent generates final answer

---

# Agent Loop

The system follows a simplified ReAct pattern:

Think → Act → Observe → Respond

---

# Components

User Interface
Handles user input.

Agent
Controls reasoning and tool selection.

Tools
Perform specific tasks such as retrieving information.

---

# Architecture Diagram

User
↓
Agent
↓
Tool Selection
↓
Tool Execution
↓
Agent Response