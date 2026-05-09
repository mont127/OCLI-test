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


def get_number(prompt: str) -> Number:
    """Get a number from user input."""
    while True:
        try:
            val = input(prompt)
            if '.' in val:
                return float(val)
            return int(val)
        except ValueError:
            print("Please enter a valid number.")


def interactive_mode():
    """Run the calculator in interactive mode."""
    print("\n=== Interactive Calculator ===")
    print("Operations: +, -, *, /, ^, %, !")
    print("Type 'quit' or 'q' to exit\n")

    while True:
        user_input = input("Enter expression (e.g. 10 + 3): ").strip()

        if user_input.lower() in ('quit', 'q', 'exit'):
            print("Goodbye!")
            break

        if not user_input:
            continue

        # Handle factorial (single number)
        if user_input.endswith('!'):
            try:
                n = int(user_input[:-1].strip())
                result = factorial(n)
                print(f"{user_input} = {result}")
            except ValueError as e:
                print(f"Error: {e}")
            continue

        # Parse binary operations
        ops = ['+', '-', '*', '/', '^', '%']
        op_found = None
        op_index = -1

        for op in ops:
            if op in user_input:
                op_found = op
                op_index = user_input.index(op)
                break

        if op_found is None:
            print("Invalid expression. Use format: number operator number")
            continue

        try:
            a = float(user_input[:op_index].strip())
            b = float(user_input[op_index+1:].strip())

            # Convert to int if possible
            if a == int(a):
                a = int(a)
            if b == int(b):
                b = int(b)

            if op_found == '+':
                result = add(a, b)
            elif op_found == '-':
                result = subtract(a, b)
            elif op_found == '*':
                result = multiply(a, b)
            elif op_found == '/':
                result = divide(a, b)
            elif op_found == '^':
                result = power(a, b)
            elif op_found == '%':
                result = modulo(a, b)

            # Format result
            if isinstance(result, float):
                if result == int(result):
                    result = int(result)
                else:
                    result = round(result, 4)

            print(f"{a} {op_found} {b} = {result}")

        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Error: Invalid expression - {e}")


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
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == '--interactive':
        interactive_mode()
    else:
        main()
