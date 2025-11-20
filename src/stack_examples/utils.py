"""Utility functions for common stack operations.

This module provides helper functions that demonstrate practical
applications of stacks, including palindrome checking, finding
maximum values, and string reversal.
"""

from typing import Any, List, Union
from stack_examples.stack import Stack


def is_palindrome(text: str, case_sensitive: bool = False) -> bool:
    """Check whether a given string is a palindrome using a stack.
    
    A palindrome is a word, phrase, or sequence that reads the same
    backward as forward (e.g., "racecar", "madam").
    
    Args:
        text: The string to check.
        case_sensitive: Whether to consider case when checking (default: False).
    
    Returns:
        bool: True if the string is a palindrome, False otherwise.
    
    Time Complexity: O(n) where n is the length of the string
    Space Complexity: O(n) for the stack
    
    Example:
        >>> is_palindrome("racecar")
        True
        >>> is_palindrome("RaceCar")
        True
        >>> is_palindrome("RaceCar", case_sensitive=True)
        False
        >>> is_palindrome("hello")
        False
        >>> is_palindrome("")
        True
        >>> is_palindrome("a")
        True
    """
    if not text:
        return True
    
    # Normalize case if needed
    check_text = text if case_sensitive else text.lower()
    
    # Push all characters onto the stack
    stack = Stack()
    for char in check_text:
        stack.push(char)
    
    # Build reversed string by popping from stack
    reversed_text = ""
    while not stack.is_empty():
        reversed_text += stack.pop()
    
    return check_text == reversed_text


def reverse_string(text: str) -> str:
    """Reverse a string using a stack.
    
    Args:
        text: The string to reverse.
    
    Returns:
        str: The reversed string.
    
    Time Complexity: O(n) where n is the length of the string
    Space Complexity: O(n) for the stack
    
    Example:
        >>> reverse_string("hello")
        'olleh'
        >>> reverse_string("Python")
        'nohtyP'
        >>> reverse_string("")
        ''
        >>> reverse_string("a")
        'a'
    """
    stack = Stack()
    for char in text:
        stack.push(char)
    
    reversed_text = ""
    while not stack.is_empty():
        reversed_text += stack.pop()
    
    return reversed_text


def find_max_in_stack(stack: Stack) -> Any:
    """Find and return the maximum value in a stack without altering its contents.
    
    This function temporarily removes all elements to find the maximum,
    then restores the stack to its original state.
    
    Args:
        stack: A Stack object containing comparable elements.
    
    Returns:
        The maximum value in the stack.
    
    Raises:
        ValueError: If the stack is empty.
    
    Time Complexity: O(n) where n is the number of elements
    Space Complexity: O(n) for temporary storage
    
    Example:
        >>> stack = Stack()
        >>> for val in [4, -7, 34, 0, 19]:
        ...     stack.push(val)
        >>> find_max_in_stack(stack)
        34
        >>> stack.size()  # Stack unchanged
        5
    """
    if stack.is_empty():
        raise ValueError("Cannot find maximum of empty stack")
    
    # Temporarily store all elements
    temp_list = []
    while not stack.is_empty():
        temp_list.append(stack.pop())
    
    # Find maximum
    max_val = max(temp_list)
    
    # Restore stack contents in original order
    for element in reversed(temp_list):
        stack.push(element)
    
    return max_val


def find_min_in_stack(stack: Stack) -> Any:
    """Find and return the minimum value in a stack without altering its contents.
    
    Args:
        stack: A Stack object containing comparable elements.
    
    Returns:
        The minimum value in the stack.
    
    Raises:
        ValueError: If the stack is empty.
    
    Time Complexity: O(n) where n is the number of elements
    Space Complexity: O(n) for temporary storage
    
    Example:
        >>> stack = Stack()
        >>> for val in [4, -7, 34, 0, 19]:
        ...     stack.push(val)
        >>> find_min_in_stack(stack)
        -7
        >>> stack.size()  # Stack unchanged
        5
    """
    if stack.is_empty():
        raise ValueError("Cannot find minimum of empty stack")
    
    temp_list = []
    while not stack.is_empty():
        temp_list.append(stack.pop())
    
    min_val = min(temp_list)
    
    for element in reversed(temp_list):
        stack.push(element)
    
    return min_val


def balanced_parentheses(expression: str) -> bool:
    """Check if parentheses in an expression are balanced using a stack.
    
    Supports multiple types of brackets: (), [], {}
    
    Args:
        expression: String containing parentheses to check.
    
    Returns:
        bool: True if all parentheses are balanced, False otherwise.
    
    Time Complexity: O(n) where n is the length of the expression
    Space Complexity: O(n) in worst case (all opening brackets)
    
    Example:
        >>> balanced_parentheses("()")
        True
        >>> balanced_parentheses("()[]{}") 
        True
        >>> balanced_parentheses("([{}])")
        True
        >>> balanced_parentheses("(]")
        False
        >>> balanced_parentheses("(()")
        False
        >>> balanced_parentheses("")
        True
    """
    stack = Stack()
    opening = "([{"
    closing = ")]}"
    pairs = {"(": ")", "[": "]", "{": "}"}
    
    for char in expression:
        if char in opening:
            stack.push(char)
        elif char in closing:
            if stack.is_empty():
                return False
            top = stack.pop()
            if pairs[top] != char:
                return False
    
    return stack.is_empty()


def evaluate_postfix(expression: str) -> float:
    """Evaluate a postfix (Reverse Polish Notation) expression using a stack.
    
    Args:
        expression: Space-separated postfix expression (e.g., "3 4 + 2 *").
    
    Returns:
        float: The result of the evaluation.
    
    Raises:
        ValueError: If the expression is invalid.
    
    Time Complexity: O(n) where n is the number of tokens
    Space Complexity: O(n) for the stack
    
    Example:
        >>> evaluate_postfix("3 4 +")
        7.0
        >>> evaluate_postfix("3 4 + 2 *")
        14.0
        >>> evaluate_postfix("15 7 1 1 + - / 3 * 2 1 1 + + -")
        5.0
    """
    if not expression:
        raise ValueError("Empty expression")
    
    stack = Stack()
    operators = {'+', '-', '*', '/'}
    
    for token in expression.split():
        if token in operators:
            if stack.size() < 2:
                raise ValueError("Invalid expression: insufficient operands")
            
            b = stack.pop()
            a = stack.pop()
            
            if token == '+':
                result = a + b
            elif token == '-':
                result = a - b
            elif token == '*':
                result = a * b
            elif token == '/':
                if b == 0:
                    raise ValueError("Division by zero")
                result = a / b
            
            stack.push(result)
        else:
            try:
                stack.push(float(token))
            except ValueError:
                raise ValueError(f"Invalid token: {token}")
    
    if stack.size() != 1:
        raise ValueError("Invalid expression: too many operands")
    
    return stack.pop()
