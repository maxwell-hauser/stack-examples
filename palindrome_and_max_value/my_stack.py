class Stack:
    """
    A simple implementation of a stack (LIFO: Last-In, First-Out)
    using a Python list as the underlying data structure.

    Example:
        >>> s = Stack()
        >>> s.is_empty()
        True
        >>> s.push('apple')
        >>> s.push('banana')
        >>> s.push('cherry')
        >>> s.size()
        3
        >>> s.peek()
        'cherry'
        >>> s.pop()
        'cherry'
        >>> s.pop()
        'banana'
        >>> s.size()
        1
        >>> s.is_empty()
        False
    """

    def __init__(self):
        """
        Initialize an empty stack.

        Example:
            >>> s = Stack()
            >>> s.is_empty()
            True
        """
        self.items = []

    def is_empty(self):
        """
        Check whether the stack is empty.

        Returns:
            bool: True if the stack has no elements, False otherwise.

        Example:
            >>> s = Stack()
            >>> s.is_empty()
            True
            >>> s.push(42)
            >>> s.is_empty()
            False
        """
        return self.items == []

    def push(self, item):
        """
        Push an item onto the top of the stack.

        Args:
            item (any): The element to be added to the stack.

        Example:
            >>> s = Stack()
            >>> s.push('x')
            >>> s.push('y')
            >>> s.size()
            2
        """
        self.items.append(item)

    def pop(self):
        """
        Remove and return the item at the top of the stack.

        Returns:
            any: The element that was at the top of the stack.

        Raises:
            IndexError: If the stack is empty when attempting to pop.

        Example:
            >>> s = Stack()
            >>> s.push('first')
            >>> s.push('second')
            >>> s.pop()
            'second'
        """
        return self.items.pop()

    def peek(self):
        """
        Return the item at the top of the stack without removing it.

        Returns:
            any: The element at the top of the stack.

        Raises:
            IndexError: If the stack is empty when attempting to peek.

        Example:
            >>> s = Stack()
            >>> s.push('alpha')
            >>> s.push('beta')
            >>> s.peek()
            'beta'
            >>> s.size()
            2
        """
        return self.items[len(self.items) - 1]

    def size(self):
        """
        Get the number of items currently in the stack.

        Returns:
            int: The size of the stack.

        Example:
            >>> s = Stack()
            >>> s.push(1)
            >>> s.push(2)
            >>> s.size()
            2
        """
        return len(self.items)

    def print_stack(self) -> None:
        """Print the contents of the stack from top to bottom.

        Example:
            >>> s = Stack(); [s.push(x) for x in 'abc']; s.print_stack()
            c
            b
            a
        """
        for item in reversed(self.items):
            print(item)


if __name__ == "__main__":
    # Simple demo
    s = Stack()
    for ch in "abcd":
        s.push(ch)
    print("Top:", s.peek())
    s.print_stack()
