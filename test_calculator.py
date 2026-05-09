#!/usr/bin/env python3
"""Simple calculator module for testing OCLI."""

from typing import Union

Number = Union[int, float]


def add(a: Number, b: Number) -> Number:
    """Add two numbers."""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Subtract b from a."""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Multiply two numbers."""
    return a * b


def divide(a: Number, b: Number) -> Number:
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(base: Number, exponent: Number) -> Number:
    """Raise base to the given exponent."""
    return base ** exponent


def modulo(a: Number, b: Number) -> Number:
    """Return the remainder of a divided by b."""
    if b == 0:
        raise ValueError("Cannot compute modulo with zero")
    return a % b


def factorial(n: int) -> int:
    """Calculate the factorial of a non-negative integer."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n in (0, 1):
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def main():
    """Run a demo of all operations."""
    x, y = 10, 3
    print(f"{x} + {y} = {add(x, y)}")
    print(f"{x} - {y} = {subtract(x, y)}")
    print(f"{x} * {y} = {multiply(x, y)}")
    print(f"{x} / {y} = {divide(x, y):.2f}")
    print(f"{x} ^ {y} = {power(x, y)}")
    print(f"{x} % {y} = {modulo(x, y)}")
    print(f"{x}! = {factorial(x)}")


if __name__ == "__main__":
    main()
