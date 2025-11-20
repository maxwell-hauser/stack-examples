"""Stack implemented using two queues.

Imports from Queue_PlistLR module.
"""
from Queue_PlistLR import QueuePlistLR, Empty


class StackTwoQueues:
    """A stack (LIFO) built using two FIFO queues.

    - ``queue1`` always holds the current stack state (front is the top).
    - ``queue2`` is a temporary buffer used during push operations.
    - push: O(n), pop: O(1).

    Example:
        >>> s = StackTwoQueues()
        >>> s.is_empty()
        True
        >>> s.push(1); s.push(2); s.push(3)
        >>> len(s)
        3
        >>> str(s)
        '3 2 1'
        >>> s.pop()
        3
        >>> str(s)
        '2 1'
        >>> len(s)
        2
    """

    def __init__(self) -> None:
        """Initialize an empty stack using two queues."""
        self.queue1 = QueuePlistLR()
        self.queue2 = QueuePlistLR()

    def is_empty(self) -> bool:
        """Return True if the stack currently stores no elements.

        Example:
            >>> s = StackTwoQueues(); s.is_empty()
            True
            >>> s.push(42); s.is_empty()
            False
        """
        return self.queue1.is_empty()

    def size(self) -> int:
        """Return the number of elements currently in the stack.

        Example:
            >>> s = StackTwoQueues(); s.push('a'); s.push('b'); s.size()
            2
        """
        return self.queue1.size()

    def push(self, item) -> None:
        """Push an item onto the top of the stack.

        Example:
            >>> s = StackTwoQueues(); s.push('x'); s.push('y'); str(s)
            'y x'
        """
        self.queue2.enqueue(item)
        while not self.queue1.is_empty():
            self.queue2.enqueue(self.queue1.dequeue())
        self.queue1, self.queue2 = self.queue2, self.queue1

    def pop(self):
        """Remove and return the top-most element.

        Raises:
            Empty: If the stack is empty.
        """
        if self.is_empty():
            raise Empty("Stack is empty")
        return self.queue1.dequeue()

    def __str__(self) -> str:  # pragma: no cover - formatting only
        return str(self.queue1)

    def __len__(self) -> int:  # pragma: no cover - trivial
        return self.size()


if __name__ == "__main__":
    # Simple smoke test - test basic stack operations
    s = StackTwoQueues()

    # Push three elements
    s.push(1)
    s.push(2)
    s.push(3)

    # Display stack state
    print("Stack:", s)
    print("Popped:", s.pop())
    print("After pop:", s)
