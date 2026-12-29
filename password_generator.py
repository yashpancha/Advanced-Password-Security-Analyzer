import secrets
import string


def generate_password(length=16):

    if length < 12 or length > 64:
        raise ValueError("Length must be between 12 and 64.")

    characters = (
        string.ascii_letters
        + string.digits
        + string.punctuation
    )

    while True:
        password = ''.join(
            secrets.choice(characters)
            for _ in range(length)
        )

        if (
            any(c.islower() for c in password)
            and any(c.isupper() for c in password)
            and any(c.isdigit() for c in password)
            and any(c in string.punctuation for c in password)
        ):
            return password