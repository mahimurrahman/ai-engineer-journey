# Tool Calling

Tool calling enables language models to interact with external systems.

Instead of only generating text, the model can generate structured instructions that call tools.

Example Tool Call

{
 "tool": "search_web",
 "arguments": {
   "query": "latest AI news"
 }
}

The program executes the tool and returns results to the model.

---

# Why Tool Calling Matters

Language models cannot:

• Access real-time data
• Query databases
• Perform calculations reliably

Tools solve these limitations.

---

# Tool Calling Workflow

User question
↓
Model decides tool
↓
Tool executes
↓
Result returned
↓
Model produces final answer