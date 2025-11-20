"""Basic Stack implementation using Python list.

This module provides a simple but complete Stack (LIFO) data structure
with all standard operations.
"""

from typing import Any, List, Optional


class Stack:
    """A stack (LIFO: Last-In, First-Out) data structure.
    
    Uses a Python list as the underlying data structure for efficient
    push and pop operations.
    
    Time Complexity:
        - push: O(1) amortized
        - pop: O(1)
        - peek: O(1)
        - is_empty: O(1)
        - size: O(1)
    
    Space Complexity: O(n) where n is the number of elements
    
    Example:
        >>> stack = Stack()
        >>> stack.push(1)
        >>> stack.push(2)
        >>> stack.push(3)
        >>> stack.peek()
        3
        >>> stack.pop()
        3
        >>> stack.size()
        2
        >>> list(stack)
        [2, 1]
    """
    
    def __init__(self) -> None:
        """Initialize an empty stack.
        
        Example:
            >>> stack = Stack()
            >>> stack.is_empty()
            True
        """
        self._items: List[Any] = []
    
    def is_empty(self) -> bool:
        """Check whether the stack is empty.
        
        Returns:
            bool: True if the stack has no elements, False otherwise.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> stack = Stack()
            >>> stack.is_empty()
            True
            >>> stack.push(42)
            >>> stack.is_empty()
            False
        """
        return len(self._items) == 0
    
    def push(self, item: Any) -> None:
        """Push an item onto the top of the stack.
        
        Args:
            item: The element to be added to the stack.
        
        Time Complexity: O(1) amortized
        Space Complexity: O(1)
        
        Example:
            >>> stack = Stack()
            >>> stack.push('x')
            >>> stack.push('y')
            >>> stack.size()
            2
        """
        self._items.append(item)
    
    def pop(self) -> Any:
        """Remove and return the item at the top of the stack.
        
        Returns:
            The element that was at the top of the stack.
        
        Raises:
            IndexError: If the stack is empty when attempting to pop.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> stack = Stack()
            >>> stack.push('first')
            >>> stack.push('second')
            >>> stack.pop()
            'second'
            >>> stack.pop()
            'first'
        """
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()
    
    def peek(self) -> Any:
        """Return the item at the top of the stack without removing it.
        
        Returns:
            The element at the top of the stack.
        
        Raises:
            IndexError: If the stack is empty when attempting to peek.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> stack = Stack()
            >>> stack.push('alpha')
            >>> stack.push('beta')
            >>> stack.peek()
            'beta'
            >>> stack.size()
            2
        """
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]
    
    def size(self) -> int:
        """Get the number of items currently in the stack.
        
        Returns:
            int: The size of the stack.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> stack = Stack()
            >>> stack.push(1)
            >>> stack.push(2)
            >>> stack.size()
            2
        """
        return len(self._items)
    
    def clear(self) -> None:
        """Remove all items from the stack.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> stack = Stack()
            >>> stack.push(1)
            >>> stack.push(2)
            >>> stack.clear()
            >>> stack.is_empty()
            True
        """
        self._items = []
    
    def to_list(self) -> List[Any]:
        """Return a list representation of the stack (top to bottom).
        
        Returns:
            List containing stack elements from top to bottom.
        
        Time Complexity: O(n)
        Space Complexity: O(n)
        
        Example:
            >>> stack = Stack()
            >>> stack.push(1)
            >>> stack.push(2)
            >>> stack.push(3)
            >>> stack.to_list()
            [3, 2, 1]
        """
        return list(reversed(self._items))
    
    def __len__(self) -> int:
        """Return the number of items in the stack.
        
        Returns:
            int: The size of the stack.
        
        Example:
            >>> stack = Stack()
            >>> stack.push(1)
            >>> stack.push(2)
            >>> len(stack)
            2
        """
        return self.size()
    
    def __bool__(self) -> bool:
        """Return True if the stack is non-empty.
        
        Returns:
            bool: True if stack has elements, False otherwise.
        
        Example:
            >>> stack = Stack()
            >>> bool(stack)
            False
            >>> stack.push(1)
            >>> bool(stack)
            True
        """
        return not self.is_empty()
    
    def __iter__(self):
        """Iterate over stack elements from top to bottom.
        
        Yields:
            Stack elements in LIFO order (top to bottom).
        
        Example:
            >>> stack = Stack()
            >>> for i in [1, 2, 3]:
            ...     stack.push(i)
            >>> list(stack)
            [3, 2, 1]
        """
        return iter(reversed(self._items))
    
    def __str__(self) -> str:
        """Return string representation of the stack.
        
        Returns:
            String showing stack contents from top to bottom.
        
        Example:
            >>> stack = Stack()
            >>> stack.push(1)
            >>> stack.push(2)
            >>> str(stack)
            'Stack([2, 1])'
        """
        return f"Stack({list(self)})"
    
    def __repr__(self) -> str:
        """Return detailed string representation of the stack.
        
        Returns:
            String representation for debugging.
        
        Example:
            >>> stack = Stack()
            >>> stack.push(1)
            >>> repr(stack)
            'Stack([1])'
        """
        return f"Stack({self._items})"
