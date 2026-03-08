# Milestone 02 — Tool Calling AI Agent

This project demonstrates how an AI agent can use external tools to answer user questions.

Instead of only generating text like a chatbot, the agent can:

• Search external information
• Process data using tools
• Combine results into a final answer

This is the foundation of modern **AI agent systems**.

---

# Objective

Build a simple AI agent that:

1. Receives a user question
2. Decides which tool to use
3. Executes the tool
4. Uses the result to generate a final response

---

# Agent Architecture

User Question
↓
LLM reasoning
↓
Tool selection
↓
Tool execution
↓
Result returned
↓
Final response

---

# Tools Implemented

Tool 1 — Web Search
Retrieves information from the internet.

Tool 2 — Text Summarization
Processes retrieved text into a short summary.

---

# Example

User Question:

"Find the latest AI news and summarize the top trends."

Agent Process:

1. Call web search tool
2. Retrieve results
3. Summarize content
4. Return answer

---

# Project Structure

```
MILESTONE-02-TOOL-CALLING-AGENT
│
├── architecture
├── research
├── examples
└── src
```

---

# Skills Learned

• Tool calling
• Agent reasoning loops
• API integration
• System architecture
• AI agent design

---

# Future Improvements

• Allow LLM to dynamically choose tools
• Add more tools (weather, news, calculator)
• Deploy as an API service
