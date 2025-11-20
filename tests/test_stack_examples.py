"""Comprehensive test suite for stack implementations and utilities."""

import pytest
from stack_examples import (
    Stack, StackTwoQueues, Empty,
    is_palindrome, find_max_in_stack, find_min_in_stack,
    reverse_string, balanced_parentheses, evaluate_postfix
)


# ============================================================================
# Stack Tests
# ============================================================================

class TestStack:
    """Tests for the basic Stack implementation."""
    
    def test_initialization(self):
        """Test stack is empty after initialization."""
        stack = Stack()
        assert stack.is_empty()
        assert stack.size() == 0
        assert len(stack) == 0
    
    def test_push_single(self):
        """Test pushing a single element."""
        stack = Stack()
        stack.push(1)
        assert not stack.is_empty()
        assert stack.size() == 1
        assert stack.peek() == 1
    
    def test_push_multiple(self):
        """Test pushing multiple elements."""
        stack = Stack()
        for i in range(1, 6):
            stack.push(i)
        assert stack.size() == 5
        assert stack.peek() == 5
    
    def test_pop_single(self):
        """Test popping a single element."""
        stack = Stack()
        stack.push(42)
        value = stack.pop()
        assert value == 42
        assert stack.is_empty()
    
    def test_pop_multiple(self):
        """Test popping multiple elements maintains LIFO order."""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        assert stack.pop() == 3
        assert stack.pop() == 2
        assert stack.pop() == 1
        assert stack.is_empty()
    
    def test_pop_empty_raises_error(self):
        """Test popping from empty stack raises IndexError."""
        stack = Stack()
        with pytest.raises(IndexError, match="pop from empty stack"):
            stack.pop()
    
    def test_peek(self):
        """Test peek returns top without removing it."""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        assert stack.peek() == 2
        assert stack.size() == 2
        assert stack.peek() == 2  # Still there
    
    def test_peek_empty_raises_error(self):
        """Test peeking empty stack raises IndexError."""
        stack = Stack()
        with pytest.raises(IndexError, match="peek from empty stack"):
            stack.peek()
    
    def test_clear(self):
        """Test clearing the stack."""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        stack.clear()
        assert stack.is_empty()
        assert stack.size() == 0
    
    def test_to_list(self):
        """Test converting stack to list (top to bottom)."""
        stack = Stack()
        for i in [1, 2, 3, 4, 5]:
            stack.push(i)
        assert stack.to_list() == [5, 4, 3, 2, 1]
    
    def test_bool_conversion(self):
        """Test boolean conversion of stack."""
        stack = Stack()
        assert not bool(stack)
        stack.push(1)
        assert bool(stack)
    
    def test_iteration(self):
        """Test iterating over stack (top to bottom)."""
        stack = Stack()
        for i in [1, 2, 3]:
            stack.push(i)
        items = list(stack)
        assert items == [3, 2, 1]
    
    def test_str_representation(self):
        """Test string representation of stack."""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        assert "Stack" in str(stack)
        assert "2" in str(stack)
    
    def test_different_data_types(self):
        """Test stack with various data types."""
        stack = Stack()
        stack.push(42)
        stack.push("hello")
        stack.push([1, 2, 3])
        stack.push({"key": "value"})
        
        assert stack.pop() == {"key": "value"}
        assert stack.pop() == [1, 2, 3]
        assert stack.pop() == "hello"
        assert stack.pop() == 42


# ============================================================================
# StackTwoQueues Tests
# ============================================================================

class TestStackTwoQueues:
    """Tests for the StackTwoQueues implementation."""
    
    def test_initialization(self):
        """Test stack is empty after initialization."""
        stack = StackTwoQueues()
        assert stack.is_empty()
        assert stack.size() == 0
        assert len(stack) == 0
    
    def test_push_single(self):
        """Test pushing a single element."""
        stack = StackTwoQueues()
        stack.push(1)
        assert not stack.is_empty()
        assert stack.size() == 1
        assert stack.peek() == 1
    
    def test_push_multiple(self):
        """Test pushing multiple elements."""
        stack = StackTwoQueues()
        for i in range(1, 6):
            stack.push(i)
        assert stack.size() == 5
        assert stack.peek() == 5
    
    def test_pop_single(self):
        """Test popping a single element."""
        stack = StackTwoQueues()
        stack.push(42)
        value = stack.pop()
        assert value == 42
        assert stack.is_empty()
    
    def test_pop_multiple(self):
        """Test popping multiple elements maintains LIFO order."""
        stack = StackTwoQueues()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        assert stack.pop() == 3
        assert stack.pop() == 2
        assert stack.pop() == 1
        assert stack.is_empty()
    
    def test_pop_empty_raises_error(self):
        """Test popping from empty stack raises Empty exception."""
        stack = StackTwoQueues()
        with pytest.raises(Empty, match="Stack is empty"):
            stack.pop()
    
    def test_peek(self):
        """Test peek returns top without removing it."""
        stack = StackTwoQueues()
        stack.push(1)
        stack.push(2)
        assert stack.peek() == 2
        assert stack.size() == 2
        assert stack.peek() == 2  # Still there
    
    def test_peek_empty_raises_error(self):
        """Test peeking empty stack raises Empty exception."""
        stack = StackTwoQueues()
        with pytest.raises(Empty, match="Stack is empty"):
            stack.peek()
    
    def test_clear(self):
        """Test clearing the stack."""
        stack = StackTwoQueues()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        stack.clear()
        assert stack.is_empty()
        assert stack.size() == 0
    
    def test_bool_conversion(self):
        """Test boolean conversion of stack."""
        stack = StackTwoQueues()
        assert not bool(stack)
        stack.push(1)
        assert bool(stack)
    
    def test_str_representation(self):
        """Test string representation of stack."""
        stack = StackTwoQueues()
        stack.push(1)
        stack.push(2)
        assert "StackTwoQueues" in str(stack)
    
    def test_interleaved_operations(self):
        """Test mixed push and pop operations."""
        stack = StackTwoQueues()
        stack.push(1)
        stack.push(2)
        assert stack.pop() == 2
        stack.push(3)
        stack.push(4)
        assert stack.pop() == 4
        assert stack.pop() == 3
        assert stack.pop() == 1


# ============================================================================
# Utility Function Tests
# ============================================================================

class TestPalindromeChecker:
    """Tests for is_palindrome function."""
    
    def test_empty_string(self):
        """Test empty string is palindrome."""
        assert is_palindrome("")
    
    def test_single_character(self):
        """Test single character is palindrome."""
        assert is_palindrome("a")
        assert is_palindrome("Z")
    
    def test_simple_palindromes(self):
        """Test simple palindrome strings."""
        assert is_palindrome("racecar")
        assert is_palindrome("madam")
        assert is_palindrome("noon")
        assert is_palindrome("level")
    
    def test_non_palindromes(self):
        """Test non-palindrome strings."""
        assert not is_palindrome("hello")
        assert not is_palindrome("world")
        assert not is_palindrome("python")
    
    def test_case_insensitive(self):
        """Test case-insensitive palindrome checking."""
        assert is_palindrome("RaceCar")
        assert is_palindrome("MadAm")
        assert is_palindrome("Noon")
    
    def test_case_sensitive(self):
        """Test case-sensitive palindrome checking."""
        assert not is_palindrome("RaceCar", case_sensitive=True)
        assert is_palindrome("racecar", case_sensitive=True)
    
    def test_long_palindrome(self):
        """Test long palindrome string."""
        assert is_palindrome("satanoscillatemymetallicsonatas")


class TestReverseString:
    """Tests for reverse_string function."""
    
    def test_empty_string(self):
        """Test reversing empty string."""
        assert reverse_string("") == ""
    
    def test_single_character(self):
        """Test reversing single character."""
        assert reverse_string("a") == "a"
    
    def test_simple_strings(self):
        """Test reversing simple strings."""
        assert reverse_string("hello") == "olleh"
        assert reverse_string("Python") == "nohtyP"
        assert reverse_string("12345") == "54321"
    
    def test_preserves_case(self):
        """Test that case is preserved."""
        assert reverse_string("HeLLo") == "oLLeH"


class TestFindMaxInStack:
    """Tests for find_max_in_stack function."""
    
    def test_empty_stack_raises_error(self):
        """Test finding max in empty stack raises ValueError."""
        stack = Stack()
        with pytest.raises(ValueError, match="Cannot find maximum of empty stack"):
            find_max_in_stack(stack)
    
    def test_single_element(self):
        """Test finding max with single element."""
        stack = Stack()
        stack.push(42)
        assert find_max_in_stack(stack) == 42
        assert stack.size() == 1
    
    def test_multiple_positive_elements(self):
        """Test finding max with multiple positive elements."""
        stack = Stack()
        for val in [4, 7, 2, 9, 1]:
            stack.push(val)
        assert find_max_in_stack(stack) == 9
        assert stack.size() == 5
    
    def test_with_negative_numbers(self):
        """Test finding max with negative numbers."""
        stack = Stack()
        for val in [4, -7, 34, 0, 19]:
            stack.push(val)
        assert find_max_in_stack(stack) == 34
    
    def test_all_negative(self):
        """Test finding max with all negative numbers."""
        stack = Stack()
        for val in [-5, -2, -10, -1]:
            stack.push(val)
        assert find_max_in_stack(stack) == -1
    
    def test_stack_unchanged(self):
        """Test that stack contents are unchanged after finding max."""
        stack = Stack()
        original = [3, 1, 4, 1, 5]
        for val in original:
            stack.push(val)
        
        find_max_in_stack(stack)
        
        result = []
        while not stack.is_empty():
            result.append(stack.pop())
        assert result == list(reversed(original))


class TestFindMinInStack:
    """Tests for find_min_in_stack function."""
    
    def test_empty_stack_raises_error(self):
        """Test finding min in empty stack raises ValueError."""
        stack = Stack()
        with pytest.raises(ValueError, match="Cannot find minimum of empty stack"):
            find_min_in_stack(stack)
    
    def test_single_element(self):
        """Test finding min with single element."""
        stack = Stack()
        stack.push(42)
        assert find_min_in_stack(stack) == 42
    
    def test_multiple_elements(self):
        """Test finding min with multiple elements."""
        stack = Stack()
        for val in [4, -7, 34, 0, 19]:
            stack.push(val)
        assert find_min_in_stack(stack) == -7


class TestBalancedParentheses:
    """Tests for balanced_parentheses function."""
    
    def test_empty_string(self):
        """Test empty string is balanced."""
        assert balanced_parentheses("")
    
    def test_simple_balanced(self):
        """Test simple balanced cases."""
        assert balanced_parentheses("()")
        assert balanced_parentheses("[]")
        assert balanced_parentheses("{}")
    
    def test_multiple_balanced(self):
        """Test multiple balanced parentheses."""
        assert balanced_parentheses("()[]{}")
        assert balanced_parentheses("({[]})")
        assert balanced_parentheses("((()))")
    
    def test_unbalanced(self):
        """Test unbalanced cases."""
        assert not balanced_parentheses("(]")
        assert not balanced_parentheses("([)]")
        assert not balanced_parentheses("(()")
        assert not balanced_parentheses(")")
        assert not balanced_parentheses("(")
    
    def test_with_other_characters(self):
        """Test with expressions containing other characters."""
        assert balanced_parentheses("if (x > 0) { return true; }")
        assert balanced_parentheses("array[0] + func(x, y)")
        assert not balanced_parentheses("if (x > 0 { return true; }")


class TestEvaluatePostfix:
    """Tests for evaluate_postfix function."""
    
    def test_simple_addition(self):
        """Test simple addition."""
        assert evaluate_postfix("3 4 +") == 7.0
    
    def test_simple_operations(self):
        """Test simple operations."""
        assert evaluate_postfix("5 3 -") == 2.0
        assert evaluate_postfix("4 2 *") == 8.0
        assert evaluate_postfix("8 2 /") == 4.0
    
    def test_complex_expression(self):
        """Test complex postfix expression."""
        assert evaluate_postfix("3 4 + 2 *") == 14.0
        assert evaluate_postfix("5 1 2 + 4 * + 3 -") == 14.0
    
    def test_empty_expression_raises_error(self):
        """Test empty expression raises ValueError."""
        with pytest.raises(ValueError, match="Empty expression"):
            evaluate_postfix("")
    
    def test_invalid_expression_raises_error(self):
        """Test invalid expression raises ValueError."""
        with pytest.raises(ValueError):
            evaluate_postfix("3 +")
        with pytest.raises(ValueError):
            evaluate_postfix("3 4 5 +")
    
    def test_division_by_zero_raises_error(self):
        """Test division by zero raises ValueError."""
        with pytest.raises(ValueError, match="Division by zero"):
            evaluate_postfix("3 0 /")
    
    def test_invalid_token_raises_error(self):
        """Test invalid token raises ValueError."""
        with pytest.raises(ValueError, match="Invalid token"):
            evaluate_postfix("3 abc +")
