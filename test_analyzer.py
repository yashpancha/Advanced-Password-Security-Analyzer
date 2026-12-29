import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from analyzer.strength import analyze_password
from analyzer.entropy import calculate_entropy
from analyzer.common_passwords import check_common_password
from analyzer.patterns import detect_patterns


def test_empty_password():
    result = analyze_password("")
    assert result["score"] == 0


def test_weak_password():
    result = analyze_password("123456")
    assert result["score"] <= 50


def test_strong_password():
    result = analyze_password("Violet!River92Cloud")
    assert result["score"] >= 50


def test_entropy():
    result = calculate_entropy("Abc123!xyz")
    assert result > 0


def test_common_password():
    assert check_common_password("123456") is True


def test_pattern_detection():
    result = detect_patterns("abc123")
    assert len(result) > 0


if __name__ == "__main__":
    test_empty_password()
    test_weak_password()
    test_strong_password()
    test_entropy()
    test_common_password()
    test_pattern_detection()

    print("All password analyzer tests passed!")
