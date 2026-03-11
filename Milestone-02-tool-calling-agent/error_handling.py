def divide_numbers(a, b):
    """
    Simple tool: divide two numbers.
    """

    try:
        result = a / b

        return {
            "status": "success",
            "result": result
        }

    except ZeroDivisionError:

        return {
            "status": "error",
            "message": "Division by zero is not allowed"
        }

    except Exception as e:

        return {
            "status": "error",
            "message": f"Unexpected error: {str(e)}"
        }


def run_demo():

    print("Case 1: Valid calculation")
    print(divide_numbers(10, 2))

    print("\nCase 2: Invalid calculation")
    print(divide_numbers(10, 0))


if __name__ == "__main__":
    run_demo()