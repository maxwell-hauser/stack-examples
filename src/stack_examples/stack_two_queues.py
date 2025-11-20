"""Stack implementation using two queues.

This module demonstrates how to implement a LIFO stack using two FIFO queues,
providing an educational example of data structure composition.
"""

from typing import Any, Optional


class Empty(Exception):
    """Exception raised when accessing empty container."""
    pass


class Queue:
    """Simple queue implementation for internal use.
    
    This is a basic FIFO queue used to build the StackTwoQueues.
    """
    
    def __init__(self) -> None:
        """Initialize an empty queue."""
        self._items = []
    
    def is_empty(self) -> bool:
        """Check if queue is empty."""
        return len(self._items) == 0
    
    def enqueue(self, item: Any) -> None:
        """Add item to rear of queue (O(1))."""
        self._items.append(item)
    
    def dequeue(self) -> Any:
        """Remove and return front element (O(n))."""
        if self.is_empty():
            raise Empty("Queue is empty")
        return self._items.pop(0)
    
    def peek(self) -> Any:
        """Return front element without removing it."""
        if self.is_empty():
            raise Empty("Queue is empty")
        return self._items[0]
    
    def size(self) -> int:
        """Return number of elements in queue."""
        return len(self._items)
    
    def __str__(self) -> str:
        """Return string representation of queue."""
        return " ".join(str(e) for e in self._items)


class StackTwoQueues:
    """A stack (LIFO) implemented using two FIFO queues.
    
    This implementation demonstrates how a LIFO structure can be built
    from FIFO structures. It uses two queues where:
    - queue1 always holds the current stack state (front is the top)
    - queue2 is a temporary buffer used during push operations
    
    Time Complexity:
        - push: O(n) - must move all elements to maintain order
        - pop: O(1) - simply dequeue from queue1
        - peek: O(1) - simply peek at queue1 front
        - is_empty: O(1)
        - size: O(1)
    
    Space Complexity: O(n) where n is the number of elements
    
    Note:
        While this implementation is educationally interesting, it's not
        practically efficient for stack operations. A list-based stack
        (see Stack class) is much more efficient.
    
    Example:
        >>> stack = StackTwoQueues()
        >>> stack.push(1)
        >>> stack.push(2)
        >>> stack.push(3)
        >>> stack.peek()
        3
        >>> stack.pop()
        3
        >>> stack.size()
        2
    """
    
    def __init__(self) -> None:
        """Initialize an empty stack using two queues.
        
        Example:
            >>> stack = StackTwoQueues()
            >>> stack.is_empty()
            True
        """
        self._queue1 = Queue()
        self._queue2 = Queue()
    
    def is_empty(self) -> bool:
        """Return True if the stack currently stores no elements.
        
        Returns:
            bool: True if stack is empty, False otherwise.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> stack = StackTwoQueues()
            >>> stack.is_empty()
            True
            >>> stack.push(42)
            >>> stack.is_empty()
            False
        """
        return self._queue1.is_empty()
    
    def size(self) -> int:
        """Return the number of elements currently in the stack.
        
        Returns:
            int: The size of the stack.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> stack = StackTwoQueues()
            >>> stack.push('a')
            >>> stack.push('b')
            >>> stack.size()
            2
        """
        return self._queue1.size()
    
    def push(self, item: Any) -> None:
        """Push an item onto the top of the stack.
        
        This operation enqueues the new item to queue2, then moves all
        existing items from queue1 to queue2, and finally swaps the queues.
        This ensures the new item is at the front of queue1.
        
        Args:
            item: The element to be added to the stack.
        
        Time Complexity: O(n) where n is the current size of the stack
        Space Complexity: O(1) additional space
        
        Example:
            >>> stack = StackTwoQueues()
            >>> stack.push('x')
            >>> stack.push('y')
            >>> stack.peek()
            'y'
        """
        # Enqueue new item to queue2
        self._queue2.enqueue(item)
        
        # Move all items from queue1 to queue2
        while not self._queue1.is_empty():
            self._queue2.enqueue(self._queue1.dequeue())
        
        # Swap the queues so queue1 has all items with new item at front
        self._queue1, self._queue2 = self._queue2, self._queue1
    
    def pop(self) -> Any:
        """Remove and return the top-most element.
        
        Returns:
            The element that was at the top of the stack.
        
        Raises:
            Empty: If the stack is empty.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> stack = StackTwoQueues()
            >>> stack.push('first')
            >>> stack.push('second')
            >>> stack.pop()
            'second'
            >>> stack.pop()
            'first'
        """
        if self.is_empty():
            raise Empty("Stack is empty")
        return self._queue1.dequeue()
    
    def peek(self) -> Any:
        """Return the top element without removing it.
        
        Returns:
            The element at the top of the stack.
        
        Raises:
            Empty: If the stack is empty.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> stack = StackTwoQueues()
            >>> stack.push(1)
            >>> stack.push(2)
            >>> stack.peek()
            2
            >>> stack.size()
            2
        """
        if self.is_empty():
            raise Empty("Stack is empty")
        return self._queue1.peek()
    
    def clear(self) -> None:
        """Remove all items from the stack.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Example:
            >>> stack = StackTwoQueues()
            >>> stack.push(1)
            >>> stack.push(2)
            >>> stack.clear()
            >>> stack.is_empty()
            True
        """
        self._queue1 = Queue()
        self._queue2 = Queue()
    
    def __len__(self) -> int:
        """Return the number of items in the stack.
        
        Returns:
            int: The size of the stack.
        
        Example:
            >>> stack = StackTwoQueues()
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
            >>> stack = StackTwoQueues()
            >>> bool(stack)
            False
            >>> stack.push(1)
            >>> bool(stack)
            True
        """
        return not self.is_empty()
    
    def __str__(self) -> str:
        """Return string representation of the stack.
        
        Returns:
            String showing stack contents from top to bottom.
        
        Example:
            >>> stack = StackTwoQueues()
            >>> stack.push(1)
            >>> stack.push(2)
            >>> str(stack)
            'StackTwoQueues(2 1)'
        """
        return f"StackTwoQueues({self._queue1})"
    
    def __repr__(self) -> str:
        """Return detailed string representation of the stack.
        
        Returns:
            String representation for debugging.
        
        Example:
            >>> stack = StackTwoQueues()
            >>> stack.push(1)
            >>> repr(stack)
            'StackTwoQueues(size=1)'
        """
        return f"StackTwoQueues(size={self.size()})"
