def is_valid_email(email):
    return '@' in email and '.' in email

def is_strong_password(pwd):
    return len(pwd) >= 8 and any(char.isdigit() for char in pwd)

def is_positive(number):
    return number > 0