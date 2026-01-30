import re

def validate_email(email: str) -> None:
    if not isinstance(email, str):
        raise ValueError('email must be a string')
    # Simple RFC-like pattern; adjust as needed
    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
    if not re.match(pattern, email):
        raise ValueError('invalid email format')
