"""
Experiment: Agent Loop

Goal:
Understand how an AI agent repeatedly decides actions.
"""

MAX_ITERATIONS = 5


def agent(question):

    for step in range(MAX_ITERATIONS):

        print(f"\nStep {step+1}")

        if "weather" in question.lower():
            print("Agent decided to call weather tool")
            return "Weather tool executed"

        elif "news" in question.lower():
            print("Agent decided to call news tool")
            return "News tool executed"

        else:
            print("Agent answered directly")
            return "Direct answer"

result = agent("What is the weather today?")

print("\nFinal result:", result)