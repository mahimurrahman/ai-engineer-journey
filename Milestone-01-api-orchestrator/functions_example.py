def square(x):
    return x * x


def greet(name):
    return f"Hello {name}"


def run_tool(tool, value):
    # controller executes tool
    return tool(value)


def main():
    result = run_tool(square, 6)
    print("Square:", result)

    message = run_tool(greet, "Mahim")
    print(message)


if __name__ == "__main__":
    main()