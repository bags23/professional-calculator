def divide(a, b):
    """Return the quotient of two numbers."""

    if b == 0:
        raise ValueError("Division by zero is not allowed.")

    return a / b
