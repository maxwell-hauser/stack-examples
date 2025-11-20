"""Interactive CLI for demonstrating stack operations and applications.

This module provides an interactive command-line interface to explore
stack data structures and their practical applications.
"""

import sys
from stack_examples import (
    Stack, StackTwoQueues,
    is_palindrome, find_max_in_stack, reverse_string,
    balanced_parentheses, evaluate_postfix
)


def print_section(title: str) -> None:
    """Print a formatted section header.
    
    Args:
        title: The section title to display.
    """
    print(f"\n{'=' * 70}")
    print(f"  {title}")
    print('=' * 70)


def demo_basic_stack() -> None:
    """Demonstrate basic stack operations."""
    print_section("Basic Stack Operations (LIFO)")
    
    print("\nCreating a stack and pushing elements...")
    stack = Stack()
    
    elements = [10, 20, 30, 40, 50]
    for elem in elements:
        stack.push(elem)
        print(f"  Pushed: {elem}, Stack size: {stack.size()}")
    
    print(f"\nPeek at top: {stack.peek()}")
    print(f"Stack is empty: {stack.is_empty()}")
    
    print("\nPopping elements (LIFO order):")
    while not stack.is_empty():
        print(f"  Popped: {stack.pop()}, Remaining size: {stack.size()}")
    
    print(f"\nStack is empty: {stack.is_empty()}")


def demo_stack_two_queues() -> None:
    """Demonstrate stack implemented with two queues."""
    print_section("Stack Using Two Queues")
    
    print("\nThis demonstrates building a LIFO stack from FIFO queues.")
    print("Note: Push is O(n), but pop is O(1)\n")
    
    stack = StackTwoQueues()
    
    elements = ['A', 'B', 'C', 'D']
    print("Pushing elements...")
    for elem in elements:
        stack.push(elem)
        print(f"  Pushed: {elem}, Stack: {stack}")
    
    print("\nPopping elements (LIFO order):")
    while not stack.is_empty():
        elem = stack.pop()
        print(f"  Popped: {elem}, Stack: {stack}")


def demo_palindrome_checker() -> None:
    """Demonstrate palindrome checking using stack."""
    print_section("Palindrome Checker")
    
    print("\nA palindrome reads the same forwards and backwards.")
    print("We use a stack to reverse the string and compare.\n")
    
    test_words = [
        "racecar",
        "madam",
        "hello",
        "noon",
        "Python",
        "level",
        "satanoscillatemymetallicsonatas"
    ]
    
    for word in test_words:
        result = is_palindrome(word)
        status = "✓ IS" if result else "✗ NOT"
        print(f"  '{word}' {status} a palindrome")


def demo_string_reversal() -> None:
    """Demonstrate string reversal using stack."""
    print_section("String Reversal with Stack")
    
    print("\nStacks naturally reverse order due to LIFO behavior.\n")
    
    test_strings = [
        "Hello",
        "Python",
        "Stack",
        "Data Structures"
    ]
    
    for text in test_strings:
        reversed_text = reverse_string(text)
        print(f"  '{text}' → '{reversed_text}'")


def demo_max_min_finder() -> None:
    """Demonstrate finding max/min values in stack."""
    print_section("Finding Maximum and Minimum in Stack")
    
    print("\nFinding extreme values while preserving stack contents.\n")
    
    stack = Stack()
    values = [15, 42, -7, 23, 8, 34, 0, -3]
    
    print(f"Values: {values}")
    for val in values:
        stack.push(val)
    
    max_val = find_max_in_stack(stack)
    print(f"\nMaximum value: {max_val}")
    
    from stack_examples.utils import find_min_in_stack
    min_val = find_min_in_stack(stack)
    print(f"Minimum value: {min_val}")
    
    print(f"\nStack size after operations: {stack.size()} (unchanged)")


def demo_balanced_parentheses() -> None:
    """Demonstrate balanced parentheses checking."""
    print_section("Balanced Parentheses Checker")
    
    print("\nStacks are perfect for checking matching brackets.\n")
    
    test_cases = [
        "()",
        "()[]{}",
        "([{}])",
        "([)]",
        "(()",
        "if (x > 0) { return true; }",
        "array[0] + func(x, y)",
        "if (x > 0 { return true; }"
    ]
    
    for expr in test_cases:
        result = balanced_parentheses(expr)
        status = "✓ Balanced" if result else "✗ Unbalanced"
        print(f"  {status}: '{expr}'")


def demo_postfix_evaluation() -> None:
    """Demonstrate postfix expression evaluation."""
    print_section("Postfix (RPN) Expression Evaluation")
    
    print("\nReverse Polish Notation uses stacks for evaluation.")
    print("Operators come after operands: '3 4 +' means 3 + 4\n")
    
    test_expressions = [
        ("3 4 +", "3 + 4"),
        ("5 3 -", "5 - 3"),
        ("4 2 *", "4 × 2"),
        ("8 2 /", "8 ÷ 2"),
        ("3 4 + 2 *", "(3 + 4) × 2"),
        ("5 1 2 + 4 * + 3 -", "5 + ((1 + 2) × 4) - 3"),
    ]
    
    for postfix, infix in test_expressions:
        try:
            result = evaluate_postfix(postfix)
            print(f"  {postfix:<20} [{infix}] = {result}")
        except Exception as e:
            print(f"  {postfix:<20} Error: {e}")


def demo_practical_applications() -> None:
    """Demonstrate practical stack applications."""
    print_section("Practical Stack Applications")
    
    print("\n1. Browser History (Back/Forward buttons)")
    print("   - Each visited page is pushed onto a stack")
    print("   - Back button pops from the stack")
    
    print("\n2. Undo/Redo Functionality")
    print("   - Each action is pushed onto an undo stack")
    print("   - Undo pops from undo stack, pushes to redo stack")
    
    print("\n3. Function Call Stack")
    print("   - Each function call is pushed onto the call stack")
    print("   - Return pops the function from the stack")
    
    print("\n4. Expression Parsing")
    print("   - Compilers use stacks for parsing expressions")
    print("   - Converting infix to postfix notation")
    
    print("\n5. Depth-First Search (DFS)")
    print("   - Graph/tree traversal using a stack")
    print("   - Explore as far as possible before backtracking")
    
    print("\nSimple Browser History Demo:")
    history = Stack()
    pages = ["google.com", "github.com", "stackoverflow.com", "python.org"]
    
    for page in pages:
        history.push(page)
        print(f"  Visited: {page}")
    
    print("\nGoing back...")
    for _ in range(2):
        if not history.is_empty():
            page = history.pop()
            print(f"  Back to: {history.peek() if not history.is_empty() else 'home'} (left {page})")


def demo_complexity_analysis() -> None:
    """Display complexity analysis for stack operations."""
    print_section("Time Complexity Analysis")
    
    print("\nBasic Stack (List-based):")
    print("  Operation    | Time Complexity | Space Complexity")
    print("  " + "-" * 55)
    print("  push         | O(1) amortized  | O(1)")
    print("  pop          | O(1)            | O(1)")
    print("  peek         | O(1)            | O(1)")
    print("  is_empty     | O(1)            | O(1)")
    print("  size         | O(1)            | O(1)")
    
    print("\nStack Using Two Queues:")
    print("  Operation    | Time Complexity | Space Complexity")
    print("  " + "-" * 55)
    print("  push         | O(n)            | O(1)")
    print("  pop          | O(1)            | O(1)")
    print("  peek         | O(1)            | O(1)")
    print("  is_empty     | O(1)            | O(1)")
    print("  size         | O(1)            | O(1)")
    
    print("\nUtility Functions:")
    print("  Function              | Time Complexity | Space Complexity")
    print("  " + "-" * 65)
    print("  is_palindrome         | O(n)            | O(n)")
    print("  reverse_string        | O(n)            | O(n)")
    print("  find_max_in_stack     | O(n)            | O(n)")
    print("  balanced_parentheses  | O(n)            | O(n)")
    print("  evaluate_postfix      | O(n)            | O(n)")
    
    print("\nWhere n is the number of elements or length of input")


def main() -> None:
    """Main entry point for the CLI demonstrations."""
    # Handle UTF-8 encoding for Windows
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding='utf-8')
    
    print("\n" + "=" * 70)
    print("  STACK EXAMPLES - Interactive Demonstrations")
    print("  Exploring Stack Data Structures and Applications")
    print("=" * 70)
    
    demos = [
        ("1", "Basic Stack Operations", demo_basic_stack),
        ("2", "Stack Using Two Queues", demo_stack_two_queues),
        ("3", "Palindrome Checker", demo_palindrome_checker),
        ("4", "String Reversal", demo_string_reversal),
        ("5", "Find Max/Min in Stack", demo_max_min_finder),
        ("6", "Balanced Parentheses", demo_balanced_parentheses),
        ("7", "Postfix Expression Evaluation", demo_postfix_evaluation),
        ("8", "Practical Applications", demo_practical_applications),
        ("9", "Complexity Analysis", demo_complexity_analysis),
    ]
    
    print("\nAvailable Demonstrations:")
    for num, title, _ in demos:
        print(f"  {num}. {title}")
    print("  0. Run all demonstrations")
    print("  q. Quit")
    
    while True:
        try:
            choice = input("\nSelect a demonstration (0-9, q): ").strip().lower()
            
            if choice == 'q':
                print("\nThank you for exploring stack examples!")
                break
            
            if choice == '0':
                for _, _, demo_func in demos:
                    demo_func()
                print("\n" + "=" * 70)
                print("  All demonstrations completed!")
                print("=" * 70)
                break
            
            # Find and run selected demo
            for num, _, demo_func in demos:
                if choice == num:
                    demo_func()
                    break
            else:
                print("Invalid choice. Please select 0-9 or q.")
        
        except KeyboardInterrupt:
            print("\n\nThank you for exploring stack examples!")
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
