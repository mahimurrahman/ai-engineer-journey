def divide(a, b):
    return a / b


def safe_divide(a, b):
    try:
        return divide(a, b)
    except ZeroDivisionError:
        return "Cannot divide by zero"


def main():
    print("10 / 2 =", safe_divide(10, 2))
    print("10 / 0 =", safe_divide(10, 0))


if __name__ == "__main__":
    main()