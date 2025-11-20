"""List-backed queue implementation (FIFO).

Provides QueuePlistLR class with O(1) enqueue and O(n) dequeue operations.
"""
from typing import Any, List


class Empty(Exception):
    """Exception raised when accessing empty container."""


class QueuePlistLR:
    """List-backed queue where enqueue is O(1) and dequeue is O(n)."""

    def __init__(self):
        """Initialize empty queue."""
        self.items = []

    def is_empty(self):
        """Check if queue is empty."""
        return len(self.items) == 0

    def enqueue(self, item):
        """Add item to rear of queue (O(1))."""
        self.items.append(item)

    def dequeue(self):
        """Remove and return front element (O(n))."""
        if self.is_empty():
            raise Empty("Queue is empty")
        return self.items.pop(0)

    def peek(self):
        """Return front element without removing it."""
        if self.is_empty():
            raise Empty("Queue is empty")
        return self.items[0]

    def size(self):
        """Return number of elements in queue."""
        return len(self.items)

    def __str__(self):
        """Return string representation of queue."""
        return " ".join(str(e) for e in self.items)

