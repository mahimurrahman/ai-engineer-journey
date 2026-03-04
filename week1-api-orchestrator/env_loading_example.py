import os
from dotenv import load_dotenv

load_dotenv()  # load .env file

name = os.getenv("USER_NAME")
age = os.getenv("AGE")

if not name or not age:
    raise ValueError("Missing environment variables")

print(f"User: {name}")
print(f"Age: {age}")