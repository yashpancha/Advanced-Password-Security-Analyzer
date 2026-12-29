
import re


def detect_patterns(password):

    patterns = []

    if not password:
        return ["Password is empty."]

    # Repeated characters
    if re.search(r"(.)\1{2,}", password):
        patterns.append("Repeated characters detected.")

    # Sequential numbers
    sequences = [
        "123", "234", "345", "456",
        "567", "678", "789", "987",
        "876", "765", "654", "543",
        "432", "321"
    ]

    for sequence in sequences:
        if sequence in password:
            patterns.append("Sequential number pattern detected.")
            break

    # Common keyboard pattern
    keyboard_patterns = [
        "qwerty", "asdf", "zxcv",
        "qwert", "asdfgh"
    ]

    if any(p in password.lower() for p in keyboard_patterns):
        patterns.append("Common keyboard pattern detected.")

    # Repeated words
    if re.search(r"(.{2,})\1+", password, re.IGNORECASE):
        patterns.append("Repeated sequence detected.")

    if not patterns:
        patterns.append("No basic predictable patterns detected.")

    return patterns
