import math


def add(a, b):
    if a is None or b is None:
        raise ValueError("Inputs cannot be empty")
    return a + b


def subtract(a, b):
    if a is None or b is None:
        raise ValueError("Inputs cannot be empty")
    return a - b


def multiply(a, b):
    if a is None or b is None:
        raise ValueError("Inputs cannot be empty")
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a, b):
    return a ** b


def square_root(a):
    if a < 0:
        raise ValueError("Cannot take square root of a negative number")
    return math.sqrt(a)
