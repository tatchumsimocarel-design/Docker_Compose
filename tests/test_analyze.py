import pytest

from scripts.analyze import calculate_availability


def test_full_availability():
    assert calculate_availability(10, 0) == 100.0


def test_no_availability():
    assert calculate_availability(0, 10) == 0.0


def test_partial_availability():
    assert calculate_availability(8, 2) == 80.0


def test_half_availability():
    assert calculate_availability(5, 5) == 50.0


def test_no_checks():
    assert calculate_availability(0, 0) == 0.0


def test_negative_up():
    with pytest.raises(ValueError):
        calculate_availability(-1, 5)


def test_negative_down():
    with pytest.raises(ValueError):
        calculate_availability(5, -1)
