# Milestone 02 — Language Models & Tool Use

This week focuses on understanding how language models interact with external tools to form AI agents.

## Concepts Learned

Attention Mechanism  
Function Calling  
Tool Selection  
Agent Loop Architecture  
Context Window Management  
Agent Safety (max iterations, error handling)

## Experiments

1. Tested Groq API
2. Tested Gemini API
3. Built simple tool call demo
4. Implemented tool selection
5. Built basic agent loop
6. Tested tool error handling

All experiments are inside the `experiments` folder.

## Project

Built a simple tool-calling AI agent that:

- retrieves weather information
- creates reminders
- demonstrates multi-tool reasoning

Project code is inside `project-agent`.

## Key Insight

Language models do not execute tools themselves.  
They generate structured outputs that describe which tool should be called.  
The application code executes the tool and feeds the result back into the model.