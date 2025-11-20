"""Palindrome check and max value operations using a stack."""
from my_stack import Stack

def palindrome(string: str) -> bool:
    """
    Check whether a given string is a palindrome using a stack.

    Args:
        string (str): The string to check.

    Returns:
        bool: True if the string is a palindrome, False otherwise.

    Example:
        >>> palindrome("racecar")
        True
        >>> palindrome("hello")
        False
    """
    s0 = Stack()
    for element in string:
        s0.push(element)

    reversed_str = ""
    while not s0.is_empty():
        reversed_str += s0.pop()

    return string == reversed_str


def maxvalue(s: Stack) -> None:
    """
    Find and print the maximum value in a stack without altering its contents.

    Args:
        s (stack): A stack object containing comparable elements.

    Example:
    >>> from my_stack import Stack
    >>> s0 = Stack()
        >>> for val in [4, -7, 34, 0, 19]:
        ...     s0.push(val)
        >>> maxvalue(s0)
        Max value: 34
    """
    temp_list = []
    while not s.is_empty():
        temp_list.append(s.pop())

    max_val = max(temp_list)
    print("Max value:", max_val)

    # Restore stack contents
    for element in reversed(temp_list):
        s.push(element)


def main():
    """
    Demonstration of palindrome checking and maxvalue on a stack.
    """
    # Palindrome checks
    print(palindrome("satanoscillatemymetallicsonatas"))  # True
    print(palindrome("fjskvcnaoisd"))  # False
    print()

    # Stack max value demo
    s0 = Stack()
    for val in [4, -7, 34, 0, 19]:
        s0.push(val)

    print("Initial stack:")
    s0.print_stack()
    print()

    maxvalue(s0)
    print()

    print("Stack after maxvalue (restored):")
    s0.print_stack()


if __name__ == '__main__':
    main()
