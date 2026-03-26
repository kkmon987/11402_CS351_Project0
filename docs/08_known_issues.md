# 08_known_issues.md

## Known Issues

This section documents the current limitations and known problems of the system.

### 1. Single Solution Limitation
The program returns only the first pair of indices that satisfies the condition.
If multiple valid pairs exist, the remaining solutions will not be reported.

### 2. No Solution Handling
If no valid pair exists, the program produces no output.
There is no explicit message indicating that no solution was found.

### 3. Input Validation
The program assumes all inputs are valid integers.
It does not handle:
- Non-integer input
- Missing input values
- Invalid input formats

### 4. Duplicate Handling Behavior
When duplicate numbers exist, the result depends on the traversal order.
This may lead to different valid outputs depending on implementation.

### 5. Scalability Concerns (Brute Force Version)
The brute force implementation has a time complexity of O(n²),
which may cause performance issues for large input sizes.

### 6. Memory Usage (Hash Version)
The hash-based implementation uses additional memory (O(n)),
which may not be optimal in memory-constrained environments.

### 7. No Modularization
The current implementation is written entirely in the `main` function.
This reduces:
- Code reusability
- Maintainability
- Testability

### 8. No Error Handling Mechanism
The program does not include exception handling or error reporting.
Unexpected input may lead to undefined behavior.

---

## Future Improvements

To enhance the system, the following improvements are recommended:

- Support returning all possible solutions
- Add user-friendly error messages
- Implement input validation
- Refactor code into reusable functions
- Improve performance for large datasets
- Add unit tests and automated testing