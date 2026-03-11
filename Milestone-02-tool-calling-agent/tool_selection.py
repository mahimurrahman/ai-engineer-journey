
MAX_ITERATIONS = 5


def agent(question):

    for step in range(MAX_ITERATIONS):

        print(f"Step {step+1}")

        if "weather" in question:
            return "Agent decided to call weather tool"

        else:
            return "Agent answered directly"

print(agent("What is the weather today?"))