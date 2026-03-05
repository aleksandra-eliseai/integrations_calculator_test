"""Unit tests for the Calculator class."""

import pytest

from calculator import Calculator


@pytest.fixture
def calc():
    """Return a Calculator instance."""
    return Calculator()


class TestAdd:
    """Tests for the add operation."""

    def test_add_positive_integers(self, calc):
        assert calc.add(2, 3) == 5

    def test_add_negative_integers(self, calc):
        assert calc.add(-2, -3) == -5

    def test_add_mixed_integers(self, calc):
        assert calc.add(-2, 5) == 3

    def test_add_floats(self, calc):
        assert calc.add(2.5, 3.5) == 6

    def test_add_zero(self, calc):
        assert calc.add(5, 0) == 5


class TestSubtract:
    """Tests for the subtract operation."""

    def test_subtract_positive_integers(self, calc):
        assert calc.subtract(5, 3) == 2

    def test_subtract_negative_integers(self, calc):
        assert calc.subtract(-5, -3) == -2

    def test_subtract_mixed_integers(self, calc):
        assert calc.subtract(5, -3) == 8

    def test_subtract_floats(self, calc):
        assert calc.subtract(5.5, 2.5) == 3

    def test_subtract_zero(self, calc):
        assert calc.subtract(5, 0) == 5


class TestMultiply:
    """Tests for the multiply operation."""

    def test_multiply_positive_integers(self, calc):
        assert calc.multiply(3, 4) == 12

    def test_multiply_negative_integers(self, calc):
        assert calc.multiply(-3, -4) == 12

    def test_multiply_mixed_integers(self, calc):
        assert calc.multiply(-3, 4) == -12

    def test_multiply_floats(self, calc):
        assert calc.multiply(2.5, 4) == 10

    def test_multiply_zero(self, calc):
        assert calc.multiply(5, 0) == 0


class TestDivide:
    """Tests for the divide operation."""

    def test_divide_positive_integers(self, calc):
        assert calc.divide(10, 2) == 5

    def test_divide_negative_integers(self, calc):
        assert calc.divide(-10, -2) == 5

    def test_divide_mixed_integers(self, calc):
        assert calc.divide(-10, 2) == -5

    def test_divide_floats(self, calc):
        assert calc.divide(7.5, 2.5) == 3

    def test_divide_with_remainder(self, calc):
        result = calc.divide(7, 2)
        assert result == 3.5

    def test_divide_by_zero(self, calc):
        with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
            calc.divide(10, 0)


class TestFormatResult:
    """Tests for result formatting."""

    def test_whole_number_float_returns_int(self, calc):
        result = calc.add(2.0, 3.0)
        assert result == 5
        assert isinstance(result, int)

    def test_decimal_returns_float(self, calc):
        result = calc.divide(5, 2)
        assert result == 2.5
        assert isinstance(result, float)

    def test_large_numbers(self, calc):
        assert calc.add(1000000, 2000000) == 3000000

    def test_small_decimals(self, calc):
        result = calc.add(0.1, 0.2)
        assert abs(result - 0.3) < 0.0001
