"""Calculator class with basic arithmetic operations."""

from typing import Union

Number = Union[int, float]


class Calculator:
    """A simple calculator that performs basic arithmetic operations."""

    def add(self, a: Number, b: Number) -> Number:
        """Add two numbers."""
        result = a + b
        return self._format_result(result)

    def subtract(self, a: Number, b: Number) -> Number:
        """Subtract b from a."""
        result = a - b
        return self._format_result(result)

    def multiply(self, a: Number, b: Number) -> Number:
        """Multiply two numbers."""
        result = a * b
        return self._format_result(result)

    def divide(self, a: Number, b: Number) -> Number:
        """Divide a by b.
        
        Raises:
            ZeroDivisionError: If b is zero.
        """
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        result = a / b
        return self._format_result(result)

    def _format_result(self, result: float) -> Number:
        """Return int if result is a whole number, otherwise float."""
        if isinstance(result, float) and result.is_integer():
            return int(result)
        return result
