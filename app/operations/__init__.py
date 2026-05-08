# app/operations.py

"""
Module: operations.py

This module contains arithmetic functions that perform addition, subtraction,
multiplication, division, and exponentiation of two numbers. These functions are
foundational for building more complex applications, such as calculators or financial tools.

Functions:
- add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]: Returns the sum of a and b.
- subtract(a: Union[int, float], b: Union[int, float]) -> Union[int, float]: Returns the difference when b is subtracted from a.
- multiply(a: Union[int, float], b: Union[int, float]) -> Union[int, float]: Returns the product of a and b.
- divide(a: Union[int, float], b: Union[int, float]) -> float: Returns the quotient when a is divided by b. Raises ValueError if b is zero.
- power(a: Union[int, float], b: Union[int, float]) -> Union[int, float]: Returns a raised to the power of b.

Usage:
These functions can be imported and used in other modules or integrated into APIs
to perform arithmetic operations based on user input.
"""

from typing import Union  # Import Union for type hinting multiple possible types

# Define a type alias for numbers that can be either int or float
Number = Union[int, float]

def add(a: Number, b: Number) -> Number:
    """
    Add two numbers and return the result.
    """
    result = a + b
    return result

def subtract(a: Number, b: Number) -> Number:
    """
    Subtract the second number from the first and return the result.
    """
    result = a - b
    return result

def multiply(a: Number, b: Number) -> Number:
    """
    Multiply two numbers and return the product.
    """
    result = a * b
    return result

def divide(a: Number, b: Number) -> float:
    """
    Divide the first number by the second and return the quotient.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    result = a / b
    return result

def power(a: Number, b: Number) -> Number:
    """
    Raise the first number to the power of the second and return the result.
    """
    result = a ** b
    return result
