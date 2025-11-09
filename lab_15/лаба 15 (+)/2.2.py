import re

def is_valid_string(s: str) -> bool:
    pattern = r'^[A-Za-z_][A-Za-z0-9_]*$'
    return bool(re.match(pattern, s))

user_input = input("Введите строку: ")
print(is_valid_string(user_input))