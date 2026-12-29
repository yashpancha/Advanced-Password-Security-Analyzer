
import math
import string


def calculate_entropy(password):

    if not password:
        return 0

    charset_size = 0

    if any(c in string.ascii_lowercase for c in password):
        charset_size += 26

    if any(c in string.ascii_uppercase for c in password):
        charset_size += 26

    if any(c in string.digits for c in password):
        charset_size += 10

    if any(c in string.punctuation for c in password):
        charset_size += len(string.punctuation)

    if charset_size == 0:
        return 0

    entropy = len(password) * math.log2(charset_size)

    return round(entropy, 2)
