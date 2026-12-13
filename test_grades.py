
from grades import (
    calculate_average,
    get_highest_grade,
    is_valid_grade,
    get_status
)


def test_calculate_average():
    assert calculate_average([70, 80, 90]) == 80


def test_average_empty_list():
    assert calculate_average([]) == 0


def test_average_single_grade():
    assert calculate_average([75]) == 75


def test_get_highest_grade():
    assert get_highest_grade([70, 95, 80]) == 95


def test_highest_empty_list():
    assert get_highest_grade([]) == 0


def test_highest_single_grade():
    assert get_highest_grade([88]) == 88


def test_valid_grade_boundaries():
    assert is_valid_grade(0) is True
    assert is_valid_grade(100) is True


def test_invalid_grades():
    assert is_valid_grade(-1) is False
    assert is_valid_grade(101) is False
    assert is_valid_grade(75.5) is False
    assert is_valid_grade(True) is False


def test_passed_status():
    assert get_status(60) == "Passed"
    assert get_status(100) == "Passed"


def test_failed_status():
    assert get_status(59) == "Failed"
    assert get_status(0) == "Failed"
