def validate_input(text):

    blocked = [
        "ignore previous",
        "system prompt",
        "api key"
    ]

    text = text.lower()

    for word in blocked:
        if word in text:
            return False

    return True

user_input = input("Ask: ")

if validate_input(user_input):
    print("Input accepted")
else:
    print("Blocked suspicious input")