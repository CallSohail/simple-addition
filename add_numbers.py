"""
Simple Addition Program
A clean and well-documented module for adding numbers.
"""

def add_two_numbers(a, b):
    """
    Add two numbers together and return the result.

    This function accepts two numeric values (int or float) and returns
    their sum. It includes basic type checking to ensure valid inputs.

    Args:
        a (int or float): The first number to add
        b (int or float): The second number to add

    Returns:
        int or float: The sum of a and b

    Raises:
        TypeError: If either argument is not a number

    Examples:
        >>> add_two_numbers(5, 3)
        8
        >>> add_two_numbers(10.5, 2.3)
        12.8
        >>> add_two_numbers(-5, 10)
        5
    """
    # Type checking to ensure inputs are numbers
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numbers (int or float)")

    # Return the sum
    return a + b


def main():
    """
    Main function demonstrating the usage of add_two_numbers with various test cases.
    """
    print("=" * 50)
    print("Simple Addition Program - Test Cases")
    print("=" * 50)

    # Test case 1: Adding two positive integers
    print("\nTest Case 1: Adding two positive integers")
    num1, num2 = 15, 27
    result = add_two_numbers(num1, num2)
    print(f"{num1} + {num2} = {result}")

    # Test case 2: Adding two floating-point numbers
    print("\nTest Case 2: Adding two floating-point numbers")
    num1, num2 = 10.5, 3.75
    result = add_two_numbers(num1, num2)
    print(f"{num1} + {num2} = {result}")

    # Test case 3: Adding a positive and a negative number
    print("\nTest Case 3: Adding positive and negative numbers")
    num1, num2 = 100, -50
    result = add_two_numbers(num1, num2)
    print(f"{num1} + {num2} = {result}")

    # Test case 4: Adding two negative numbers
    print("\nTest Case 4: Adding two negative numbers")
    num1, num2 = -15, -25
    result = add_two_numbers(num1, num2)
    print(f"{num1} + {num2} = {result}")

    # Test case 5: Adding zero
    print("\nTest Case 5: Adding with zero")
    num1, num2 = 42, 0
    result = add_two_numbers(num1, num2)
    print(f"{num1} + {num2} = {result}")

    # Test case 6: Error handling - invalid input
    print("\nTest Case 6: Error handling with invalid input")
    try:
        result = add_two_numbers("hello", 5)
        print(f"Result: {result}")
    except TypeError as e:
        print(f"Error caught: {e}")

    print("\n" + "=" * 50)
    print("All test cases completed!")
    print("=" * 50)


if __name__ == "__main__":
    main()
