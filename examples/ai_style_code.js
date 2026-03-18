/**
 * Advanced calculation utility module for mathematical operations
 * Provides comprehensive functionality for basic arithmetic operations
 */

/**
 * Calculate the sum of two numeric values with comprehensive validation
 * @param {number} firstNumber - The first numeric value to add
 * @param {number} secondNumber - The second numeric value to add
 * @returns {number} The calculated sum of the two input values
 * @throws {TypeError} When input parameters are not valid numbers
 * @example
 * const result = calculateSumOfTwoNumbers(5, 3);
 * console.log(result); // Output: 8
 */
const calculateSumOfTwoNumbers = (firstNumber, secondNumber) => {
    // Validate input parameters to ensure they are valid numbers
    if (typeof firstNumber !== 'number' || isNaN(firstNumber)) {
        throw new TypeError('First parameter must be a valid number');
    }
    if (typeof secondNumber !== 'number' || isNaN(secondNumber)) {
        throw new TypeError('Second parameter must be a valid number');
    }
    
    // Perform the calculation and return the result
    const calculationResult = firstNumber + secondNumber;
    return calculationResult;
};

/**
 * Process an array of numbers by applying a multiplication factor
 * @param {Array<number>} inputNumberArray - Array of numbers to process
 * @param {number} multiplicationFactor - Factor to multiply each element
 * @returns {Array<number>} New array with multiplied values
 * @throws {TypeError} When input is not a valid array or factor is not a number
 */
const processNumberArrayWithMultiplication = (inputNumberArray, multiplicationFactor) => {
    // Validate input array parameter
    if (!Array.isArray(inputNumberArray)) {
        throw new TypeError('Input must be a valid array');
    }
    
    // Validate multiplication factor parameter
    if (typeof multiplicationFactor !== 'number' || isNaN(multiplicationFactor)) {
        throw new TypeError('Multiplication factor must be a valid number');
    }
    
    // Validate array elements to ensure they are all numbers
    for (const currentElement of inputNumberArray) {
        if (typeof currentElement !== 'number' || isNaN(currentElement)) {
            throw new TypeError('All array elements must be valid numbers');
        }
    }
    
    // Process the array and return the results
    const processedResultArray = inputNumberArray.map(currentElement => {
        return currentElement * multiplicationFactor;
    });
    
    return processedResultArray;
};

/**
 * Main execution function to demonstrate mathematical operations
 * Serves as the entry point for the application
 */
const executeMainCalculationProcess = async () => {
    try {
        // Initialize input data for calculations
        const primaryInputValue = 10;
        const secondaryInputValue = 5;
        const inputDataArray = [1, 2, 3, 4, 5];
        const multiplicationFactorValue = 2;
        
        // Perform sum calculation with error handling
        const sumCalculationResult = calculateSumOfTwoNumbers(
            primaryInputValue, 
            secondaryInputValue
        );
        console.log(`Sum calculation result: ${sumCalculationResult}`);
        
        // Process array multiplication with error handling
        const arrayProcessingResult = processNumberArrayWithMultiplication(
            inputDataArray, 
            multiplicationFactorValue
        );
        console.log(`Array processing result: ${arrayProcessingResult.join(', ')}`);
        
    } catch (errorInstance) {
        console.error(`An error occurred during execution: ${errorInstance.message}`);
        process.exit(1);
    }
};

// Execute the main calculation process
executeMainCalculationProcess()
    .then(() => {
        console.log('All calculations completed successfully');
    })
    .catch((errorInstance) => {
        console.error(`Execution failed: ${errorInstance.message}`);
    });