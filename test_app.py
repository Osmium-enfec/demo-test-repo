import sys

sys.path.insert(0, "/workspace/student")

from app import add, divide  # noqa: E402


def test_add_positive_numbers():
    assert add(2, 3) == 5


def test_add_negative_numbers():
    assert add(-2, -4) == -6


def test_divide_normal_case():
    assert divide(10, 2) == 5


def test_divide_fractional_case():
    assert divide(7, 2) == 3.5


def test_divide_by_zero_raises():
    try:
        divide(10, 0)
        assert False, "Expected ValueError"
    except ValueError as exc:
        assert "division by zero" in str(exc)
