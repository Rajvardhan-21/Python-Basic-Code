#!/usr/bin/env python3
"""
====================================================================
              CODING PRACTICE - 10 CORE PYTHON PROGRAMS
        Refactored with Best Practices, Input Validation,
           Modular Functions, and Clean CLI Navigation
====================================================================
"""

from typing import List, Optional


# ====================================================================
#                         HELPER UTILITIES
# ====================================================================

def get_int_input(prompt: str, min_val: Optional[int] = None) -> int:
    """Safely prompt the user for an integer with optional minimum bound."""
    while True:
        try:
            value = int(input(prompt).strip())
            if min_val is not None and value < min_val:
                print(f"Error: Please enter an integer >= {min_val}.")
                continue
            return value
        except ValueError:
            print("Invalid input! Please enter a valid integer.")


def get_int_list_input(prompt: str) -> List[int]:
    """Safely prompt the user for a space-separated list of integers."""
    while True:
        raw = input(prompt).strip()
        if not raw:
            print("Error: List cannot be empty.")
            continue
        try:
            return [int(x) for x in raw.split()]
        except ValueError:
            print("Invalid input! Enter integers separated by spaces (e.g., 10 20 30).")


# ====================================================================
#                       CORE LOGIC FUNCTIONS
# ====================================================================

def is_even(num: int) -> bool:
    """Return True if num is even, False otherwise."""
    return num % 2 == 0


def find_largest_of_three(a: float, b: float, c: float) -> float:
    """Return the largest of three numbers."""
    return max(a, b, c)


def is_prime(num: int) -> bool:
    """Return True if num is a prime number using O(sqrt(n)) trial division."""
    if num <= 1:
        return False
    if num <= 3:
        return True
    if num % 2 == 0 or num % 3 == 0:
        return False

    i = 5
    while i * i <= num:
        if num % i == 0 or num % (i + 2) == 0:
            return False
        i += 6
    return True


def calculate_factorial(num: int) -> int:
    """Return the factorial of a non-negative integer."""
    if num < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(2, num + 1):
        result *= i
    return result


def generate_fibonacci(terms: int) -> List[int]:
    """Return a list containing the first `terms` Fibonacci numbers."""
    if terms <= 0:
        return []
    series = []
    a, b = 0, 1
    for _ in range(terms):
        series.append(a)
        a, b = b, a + b
    return series


def reverse_integer(num: int) -> int:
    """Reverse the digits of an integer while preserving its sign."""
    sign = -1 if num < 0 else 1
    num = abs(num)
    reversed_num = 0
    while num > 0:
        reversed_num = reversed_num * 10 + (num % 10)
        num //= 10
    return sign * reversed_num


def is_palindrome_number(num: int) -> bool:
    """Return True if a non-negative integer reads the same backward."""
    if num < 0:
        return False
    return num == reverse_integer(num)


def calculate_list_sum(numbers: List[int]) -> int:
    """Return the sum of elements in a list."""
    total = 0
    for num in numbers:
        total += num
    return total


def find_largest_in_list(numbers: List[int]) -> int:
    """Return the maximum element in a non-empty list."""
    if not numbers:
        raise ValueError("Cannot find the largest element of an empty list.")
    largest = numbers[0]
    for num in numbers[1:]:
        if num > largest:
            largest = num
    return largest


def linear_search_index(numbers: List[int], target: int) -> int:
    """Return the first index of target in numbers, or -1 if not found."""
    for idx, val in enumerate(numbers):
        if val == target:
            return idx
    return -1


# ====================================================================
#                       CLI INTERACTION HANDLERS
# ====================================================================

def run_even_odd() -> None:
    num = get_int_input("Enter an integer: ")
    status = "Even" if is_even(num) else "Odd"
    print(f"Result: {num} is an {status} number.")


def run_largest_three() -> None:
    a = get_int_input("Enter first number: ")
    b = get_int_input("Enter second number: ")
    c = get_int_input("Enter third number: ")
    print(f"Result: Largest number is {find_largest_of_three(a, b, c)}.")


def run_prime_number() -> None:
    num = get_int_input("Enter an integer: ")
    if is_prime(num):
        print(f"Result: {num} is a Prime number.")
    else:
        print(f"Result: {num} is NOT a Prime number.")


def run_factorial() -> None:
    num = get_int_input("Enter a non-negative integer: ", min_val=0)
    print(f"Result: {num}! = {calculate_factorial(num)}")


def run_fibonacci() -> None:
    terms = get_int_input("Enter number of terms (positive integer): ", min_val=1)
    series = generate_fibonacci(terms)
    print("Fibonacci Series:", " ".join(map(str, series)))


def run_reverse_number() -> None:
    num = get_int_input("Enter an integer: ")
    print(f"Result: Reversed number is {reverse_integer(num)}.")


def run_palindrome() -> None:
    num = get_int_input("Enter an integer: ")
    if is_palindrome_number(num):
        print(f"Result: {num} is a Palindrome number.")
    else:
        print(f"Result: {num} is NOT a Palindrome number.")


def run_list_sum() -> None:
    numbers = get_int_list_input("Enter integers separated by spaces: ")
    print(f"List: {numbers}")
    print(f"Result: Sum = {calculate_list_sum(numbers)}")


def run_largest_list() -> None:
    numbers = get_int_list_input("Enter integers separated by spaces: ")
    print(f"List: {numbers}")
    print(f"Result: Largest element = {find_largest_in_list(numbers)}")


def run_linear_search() -> None:
    numbers = get_int_list_input("Enter integers separated by spaces: ")
    target = get_int_input("Enter element to search: ")
    index = linear_search_index(numbers, target)
    if index != -1:
        print(f"Result: Element {target} found at index {index}.")
    else:
        print(f"Result: Element {target} not found in the list.")


# ====================================================================
#                             MAIN MENU
# ====================================================================

def main() -> None:
    menu_actions = {
        1: ("Even or Odd", run_even_odd),
        2: ("Largest of Three Numbers", run_largest_three),
        3: ("Prime Number Check", run_prime_number),
        4: ("Factorial", run_factorial),
        5: ("Fibonacci Series", run_fibonacci),
        6: ("Reverse a Number", run_reverse_number),
        7: ("Palindrome Number Check", run_palindrome),
        8: ("Sum of List Elements", run_list_sum),
        9: ("Largest Element in List", run_largest_list),
        10: ("Linear Search", run_linear_search),
    }

    while True:
        print("\n" + "=" * 52)
        print("           PYTHON & DSA CODING PRACTICE")
        print("=" * 52)
        for key, (label, _) in menu_actions.items():
            print(f"{key:2d}. {label}")
        print("11. Exit")

        choice = get_int_input("\nEnter your choice (1-11): ")

        if choice == 11:
            print("\nThank you for practicing. Goodbye!")
            break
        elif choice in menu_actions:
            print(f"\n--- {menu_actions[choice][0]} ---")
            menu_actions[choice][1]()
        else:
            print("Invalid choice! Please select a number between 1 and 11.")


if __name__ == "__main__":
    main()
