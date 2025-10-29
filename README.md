# Simple Addition Program

A clean, well-documented Python program that demonstrates basic arithmetic operations by adding two numbers together.

## Description

This program provides a simple function to add two numbers (integers or floating-point values) with proper error handling and type checking. It's designed as a learning resource for beginners and demonstrates Python best practices including:

- Clear function documentation with docstrings
- Type checking and validation
- Comprehensive error handling
- Multiple test cases
- Clean, readable code structure

## Features

- Adds two numbers (integers or floats)
- Validates input types
- Raises appropriate errors for invalid inputs
- Includes 6 comprehensive test cases
- Fully documented with examples

## Requirements

- Python 3.6 or higher
- No external dependencies required

## Installation

1. Clone the repository:
```bash
git clone https://github.com/CallSohail/simple-addition.git
cd simple-addition
```

2. No additional installation needed - it's pure Python!

## Usage

### Running the Program

Simply execute the Python file to run all test cases:

```bash
python add_numbers.py
```

### Using the Function in Your Code

```python
from add_numbers import add_two_numbers

# Add two integers
result = add_two_numbers(10, 20)
print(result)  # Output: 30

# Add two floats
result = add_two_numbers(5.5, 2.3)
print(result)  # Output: 7.8

# Add negative numbers
result = add_two_numbers(-15, -10)
print(result)  # Output: -25
```

## Example Output

When you run the program, you'll see output like this:

```
==================================================
Simple Addition Program - Test Cases
==================================================

Test Case 1: Adding two positive integers
15 + 27 = 42

Test Case 2: Adding two floating-point numbers
10.5 + 3.75 = 14.25

Test Case 3: Adding positive and negative numbers
100 + -50 = 50

Test Case 4: Adding two negative numbers
-15 + -25 = -40

Test Case 5: Adding with zero
42 + 0 = 42

Test Case 6: Error handling with invalid input
Error caught: Both arguments must be numbers (int or float)

==================================================
All test cases completed!
==================================================
```

## Function Reference

### `add_two_numbers(a, b)`

Adds two numbers together and returns the result.

**Parameters:**
- `a` (int or float): The first number to add
- `b` (int or float): The second number to add

**Returns:**
- (int or float): The sum of a and b

**Raises:**
- `TypeError`: If either argument is not a number

**Examples:**
```python
>>> add_two_numbers(5, 3)
8
>>> add_two_numbers(10.5, 2.3)
12.8
>>> add_two_numbers(-5, 10)
5
```

## Error Handling

The function includes robust error handling:
- Validates that both inputs are numeric (int or float)
- Raises `TypeError` with a clear message for invalid inputs
- All test cases include error handling demonstrations

## Contributing

Feel free to fork this repository and submit pull requests for any improvements!

## License

This project is open source and available for educational purposes.

## Author

Created by CallSohail

## Acknowledgments

This program demonstrates fundamental Python programming concepts and serves as a starting point for learning Python development.
