
import re
from zxcvbn import zxcvbn


def analyze_password(password):

    if not password:
        return {
            "score": 0,
            "strength": "Very Weak",
            "checks": {},
            "feedback": ["Please enter a password."]
        }

    result = zxcvbn(password)
    score = result["score"]

    levels = {
        0: "Very Weak",
        1: "Weak",
        2: "Medium",
        3: "Strong",
        4: "Very Strong"
    }

    checks = {
        "Length": len(password) >= 12,
        "Uppercase": bool(re.search(r"[A-Z]", password)),
        "Lowercase": bool(re.search(r"[a-z]", password)),
        "Numbers": bool(re.search(r"[0-9]", password)),
        "Symbols": bool(re.search(r"[^A-Za-z0-9]", password))
    }

    return {
        "score": score * 25,
        "strength": levels[score],
        "checks": checks,
        "feedback": result["feedback"]["suggestions"]
    }
