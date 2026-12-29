
COMMON_PASSWORDS = {
    "123456",
    "12345678",
    "password",
    "password123",
    "admin",
    "qwerty",
    "abc123",
    "welcome",
    "iloveyou",
    "admin123",
    "letmein",
    "monkey",
    "football",
    "dragon",
    "111111"
}


def check_common_password(password):

    if not password:
        return False

    return password.lower() in COMMON_PASSWORDS
