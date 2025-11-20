"""Stack Examples - Comprehensive stack data structure implementations.

This package provides multiple stack implementations with various features:
- Basic Stack with LIFO operations
- StackTwoQueues: Stack implemented using two queues
- Utility functions for palindrome checking and finding maximum values
- Educational examples and demonstrations

All implementations include type hints, comprehensive docstrings, and complexity analysis.
"""

from typing import List, Any, Optional

__version__ = "0.1.0"

# Import Stack implementations
from stack_examples.stack import Stack
from stack_examples.stack_two_queues import StackTwoQueues, Empty
from stack_examples.utils import (
    is_palindrome, find_max_in_stack, find_min_in_stack,
    reverse_string, balanced_parentheses, evaluate_postfix
)

__all__ = [
    # Classes
    "Stack",
    "StackTwoQueues",
    "Empty",
    # Utility functions
    "is_palindrome",
    "find_max_in_stack",
    "find_min_in_stack",
    "reverse_string",
    "balanced_parentheses",
    "evaluate_postfix",
]
