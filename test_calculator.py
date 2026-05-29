import pytest
import calculator

@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (3.5, 2.5, 6),
    (0, 0, 0),
    (-1, -1, -2),
    (-5, 8, 3)
])
def test_add(a, b, expected):
    assert calculator.add(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (3, 2, 1),
    (8.5, 3.5, 5),
    (0, 0, 0),
    (-1, -1, 0),
    (-5, 8, -13)
])
def test_subtract(a, b, expected):
    assert calculator.subtract(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (3, 2, 6),
    (8.5, 4, 34),
    (0, 5, 0),
    (-1, -1, 1),
    (-5, 3, -15)
])
def test_multiply(a, b, expected):
    assert calculator.multiply(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (8, 0.5, 16),
    (5, 0, ValueError),
    (-4, -2, 2),
    (0, 3, 0)
])
def test_divide(a, b, expected):
    if b == 0:
        with pytest.raises(ValueError):
            calculator.divide(a, b)
        return
    assert calculator.divide(a, b) == expected
