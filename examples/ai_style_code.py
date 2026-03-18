"""
Mathematical calculation utility module.
This module provides functions for basic mathematical operations.
"""

from typing import Union, List
import sys


def calculate_sum_of_two_numbers(first_number: Union[int, float], 
                                second_number: Union[int, float]) -> Union[int, float]:
    """
    Calculate the sum of two numbers.
    
    This function takes two numeric inputs and returns their sum.
    It supports both integers and floating-point numbers.
    
    Args:
        first_number (Union[int, float]): The first number to add
        second_number (Union[int, float]): The second number to add
        
    Returns:
        Union[int, float]: The sum of the two input numbers
        
    Raises:
        TypeError: If either input is not a number
        
    Example:
        >>> calculate_sum_of_two_numbers(5, 3)
        8
        >>> calculate_sum_of_two_numbers(2.5, 1.5)
        4.0
    """
    # Validate input parameters
    if not isinstance(first_number, (int, float)):
        raise TypeError("First number must be a numeric value")
    if not isinstance(second_number, (int, float)):
        raise TypeError("Second number must be a numeric value")
    
    # Calculate and return the sum
    result = first_number + second_number
    return result


def calculate_factorial_iteratively(input_number: int) -> int:
    """
    Calculate the factorial of a given integer using iterative approach.
    
    This function computes the factorial of a non-negative integer
    using an iterative method for better performance with large numbers.
    
    Args:
        input_number (int): The non-negative integer to calculate factorial for
        
    Returns:
        int: The factorial of the input number
        
    Raises:
        ValueError: If input is negative
        TypeError: If input is not an integer
        
    Example:
        >>> calculate_factorial_iteratively(5)
        120
        >>> calculate_factorial_iteratively(0)
        1
    """
    # Validate input parameter
    if not isinstance(input_number, int):
        raise TypeError("Input must be an integer")
    if input_number < 0:
        raise ValueError("Input must be non-negative")
    
    # Handle base case
    if input_number <= 1:
        return 1
    
    # Calculate factorial iteratively
    factorial_result = 1
    for current_number in range(2, input_number + 1):
        factorial_result *= current_number
    
    return factorial_result


def process_number_list_with_multiplication(input_list: List[Union[int, float]], 
                                          multiplier_value: Union[int, float]) -> List[Union[int, float]]:
    """
    Process a list of numbers by multiplying each element by a given multiplier.
    
    This function takes a list of numeric values and multiplies each element
    by the specified multiplier value, returning a new list with the results.
    
    Args:
        input_list (List[Union[int, float]]): List of numbers to process
        multiplier_value (Union[int, float]): Value to multiply each element by
        
    Returns:
        List[Union[int, float]]: New list with multiplied values
        
    Raises:
        TypeError: If input_list is not a list or contains non-numeric values
        TypeError: If multiplier_value is not numeric
        
    Example:
        >>> process_number_list_with_multiplication([1, 2, 3], 2)
        [2, 4, 6]
    """
    # Validate input parameters
    if not isinstance(input_list, list):
        raise TypeError("Input must be a list")
    if not isinstance(multiplier_value, (int, float)):
        raise TypeError("Multiplier must be a numeric value")
    
    # Validate list elements
    for element in input_list:
        if not isinstance(element, (int, float)):
            raise TypeError("All list elements must be numeric")
    
    # Process the list and return results
    processed_results = []
    for current_element in input_list:
        multiplied_value = current_element * multiplier_value
        processed_results.append(multiplied_value)
    
    return processed_results


def main_execution_function():
    """
    Main function to demonstrate the mathematical calculation utilities.
    
    This function serves as the entry point and demonstrates the usage
    of all the mathematical functions defined in this module.
    """
    try:
        # Initialize input data
        number_list_data = [1, 2, 3, 4, 5]
        first_calculation_input = 10
        second_calculation_input = 5
        multiplication_factor = 2
        
        # Perform sum calculation
        sum_calculation_result = calculate_sum_of_two_numbers(
            first_calculation_input, 
            second_calculation_input
        )
        print(f"Sum calculation result: {sum_calculation_result}")
        
        # Perform factorial calculation
        factorial_calculation_result = calculate_factorial_iteratively(5)
        print(f"Factorial calculation result: {factorial_calculation_result}")
        
        # Process number list
        processed_list_result = process_number_list_with_multiplication(
            number_list_data, 
            multiplication_factor
        )
        print(f"Processed list result: {processed_list_result}")
        
    except Exception as exception_instance:
        print(f"An error occurred during execution: {str(exception_instance)}")
        sys.exit(1)


if __name__ == "__main__":
    main_execution_function()