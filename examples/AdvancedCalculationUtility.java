/**
 * Comprehensive mathematical calculation utility class
 * Provides robust functionality for basic arithmetic operations
 * with extensive error handling and validation mechanisms
 */
public class AdvancedCalculationUtility {
    
    /**
     * Calculate the sum of two integer values with comprehensive validation
     * 
     * @param firstNumberInput The first integer value to be added
     * @param secondNumberInput The second integer value to be added
     * @return The calculated sum of the two input parameters  
     * @throws IllegalArgumentException if either input parameter is invalid
     * @throws ArithmeticException if the calculation results in overflow
     */
    public static int calculateSumOfTwoIntegers(int firstNumberInput, int secondNumberInput) {
        // Validate input parameters to ensure they are within acceptable range
        if (firstNumberInput < Integer.MIN_VALUE || firstNumberInput > Integer.MAX_VALUE) {
            throw new IllegalArgumentException("First number input is outside valid integer range");
        }
        if (secondNumberInput < Integer.MIN_VALUE || secondNumberInput > Integer.MAX_VALUE) {
            throw new IllegalArgumentException("Second number input is outside valid integer range");
        }
        
        // Check for potential overflow conditions before performing calculation
        if (firstNumberInput > 0 && secondNumberInput > Integer.MAX_VALUE - firstNumberInput) {
            throw new ArithmeticException("Calculation would result in integer overflow");
        }
        if (firstNumberInput < 0 && secondNumberInput < Integer.MIN_VALUE - firstNumberInput) {
            throw new ArithmeticException("Calculation would result in integer underflow");
        }
        
        // Perform the calculation and return the validated result
        int calculationResult = firstNumberInput + secondNumberInput;
        return calculationResult;
    }
    
    /**
     * Process an array of integers by applying multiplication with a specified factor
     * 
     * @param inputNumberArray Array of integer values to be processed
     * @param multiplicationFactor Integer factor to multiply each array element
     * @return New array containing the multiplication results
     * @throws NullPointerException if the input array is null
     * @throws IllegalArgumentException if array is empty or factor is invalid
     */
    public static int[] processIntegerArrayWithMultiplication(int[] inputNumberArray, int multiplicationFactor) {
        // Validate input array parameter to ensure it is not null
        if (inputNumberArray == null) {
            throw new NullPointerException("Input number array cannot be null");
        }
        
        // Validate array length to ensure it contains elements
        if (inputNumberArray.length == 0) {
            throw new IllegalArgumentException("Input number array cannot be empty");
        }
        
        // Validate multiplication factor to ensure it is within acceptable range
        if (multiplicationFactor == 0) {
            throw new IllegalArgumentException("Multiplication factor cannot be zero");
        }
        
        // Initialize result array with the same length as input array
        int[] processedResultArray = new int[inputNumberArray.length];
        
        // Process each element in the input array with error handling
        for (int currentIndex = 0; currentIndex < inputNumberArray.length; currentIndex++) {
            try {
                // Check for potential overflow before multiplication
                if (inputNumberArray[currentIndex] != 0 && 
                    Math.abs(multiplicationFactor) > Integer.MAX_VALUE / Math.abs(inputNumberArray[currentIndex])) {
                    throw new ArithmeticException("Multiplication would cause overflow at index " + currentIndex);
                }
                
                // Perform multiplication and store result
                processedResultArray[currentIndex] = inputNumberArray[currentIndex] * multiplicationFactor;
                
            } catch (ArithmeticException arithmeticException) {
                System.err.println("Arithmetic error processing element at index " + currentIndex + 
                                 ": " + arithmeticException.getMessage());
                throw arithmeticException;
            }
        }
        
        return processedResultArray;
    }
    
    /**
     * Main execution method that demonstrates the calculation utility functionality
     * Serves as the primary entry point for the application
     * 
     * @param commandLineArguments Array of command line arguments passed to the application
     */
    public static void main(String[] commandLineArguments) {
        try {
            // Initialize primary input values for demonstration purposes
            final int primaryCalculationInput = 10;
            final int secondaryCalculationInput = 5;
            final int multiplicationFactorValue = 2;
            final int[] inputDataArray = {1, 2, 3, 4, 5};
            
            // Perform sum calculation with comprehensive error handling
            int sumCalculationResult = calculateSumOfTwoIntegers(
                primaryCalculationInput, 
                secondaryCalculationInput
            );
            System.out.println("Sum calculation result: " + sumCalculationResult);
            
            // Perform array processing with comprehensive error handling
            int[] arrayProcessingResult = processIntegerArrayWithMultiplication(
                inputDataArray, 
                multiplicationFactorValue
            );
            
            // Display array processing results in formatted output
            System.out.print("Array processing result: ");
            for (int currentIndex = 0; currentIndex < arrayProcessingResult.length; currentIndex++) {
                System.out.print(arrayProcessingResult[currentIndex]);
                if (currentIndex < arrayProcessingResult.length - 1) {
                    System.out.print(", ");
                }
            }
            System.out.println();
            
            System.out.println("All calculations completed successfully");
            
        } catch (IllegalArgumentException illegalArgumentException) {
            System.err.println("Invalid argument error: " + illegalArgumentException.getMessage());
            System.exit(1);
        } catch (ArithmeticException arithmeticException) {
            System.err.println("Arithmetic calculation error: " + arithmeticException.getMessage());
            System.exit(1);
        } catch (Exception generalException) {
            System.err.println("Unexpected error occurred: " + generalException.getMessage());
            generalException.printStackTrace();
            System.exit(1);
        }
    }
}