#!/usr/bin/env python3
"""Simple calculator module for testing OCLI."""


def add(a, b):
    """Add two numbers."""
    return a + b


def subtract(a, b):
    """Subtract b from a."""
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(base, exponent):
    """Raise base to the given exponent."""
    return base ** exponent


def modulo(a, b):
    """Return the remainder of a divided by b."""
    if b == 0:
        raise ValueError("Cannot compute modulo with zero")
    return a % b


def main():
    """Run a demo of all operations."""
    x, y = 10, 3
    print(f"{x} + {y} = {add(x, y)}")
    print(f"{x} - {y} = {subtract(x, y)}")
    print(f"{x} * {y} = {multiply(x, y)}")
    print(f"{x} / {y} = {divide(x, y):.2f}")
    print(f"{x} ^ {y} = {power(x, y)}")
    print(f"{x} % {y} = {modulo(x, y)}")


if __name__ == "__main__":
    main()
