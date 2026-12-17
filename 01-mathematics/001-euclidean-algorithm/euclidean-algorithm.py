"""
PG Algorithm Lab
Algorithm #001 — Euclidean Algorithm

Category     : Mathematics / Number Theory
Difficulty   : Easy
Language     : Python
Author       : PG

Description:
    Calculate the Greatest Common Divisor (GCD)
    of two integers using different approaches.

Implementations:
    1. Iterative Euclidean Algorithm
    2. Recursive Euclidean Algorithm
    3. Subtraction-based Algorithm
    4. Step-by-step Visualization

Mathematical Foundation:
    gcd(a, b) = gcd(b, a mod b)
    gcd(a, 0) = abs(a)

Convention:
    gcd(0, 0) = 0

Stay curious. Think deeply. Build openly.
"""


# ============================================================
# 01. ITERATIVE APPROACH
# ============================================================

def gcd_iterative(a: int, b: int) -> int:
    """
    Calculate GCD using the iterative Euclidean algorithm.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        The greatest common divisor of a and b.

    Complexity for positive inputs:
        Time: O(log(min(a, b)))
        Auxiliary Space: O(1)

    Example:
        >>> gcd_iterative(48, 18)
        6
    """

    # Convert negative integers to positive values.
    a, b = abs(a), abs(b)

    # Repeat until the remainder becomes zero.
    while b != 0:
        a, b = b, a % b

    return a


# ============================================================
# 02. RECURSIVE APPROACH
# ============================================================

def gcd_recursive(a: int, b: int) -> int:
    """
    Calculate GCD using recursion.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        The greatest common divisor of a and b.

    Complexity for positive inputs:
        Time: O(log(min(a, b)))
        Auxiliary Space: O(log(min(a, b)))

    Example:
        >>> gcd_recursive(48, 18)
        6
    """

    a, b = abs(a), abs(b)

    # Base case.
    if b == 0:
        return a

    # Recursive case.
    return gcd_recursive(b, a % b)


# ============================================================
# 03. SUBTRACTION-BASED APPROACH
# ============================================================

def gcd_subtraction(a: int, b: int) -> int:
    """
    Calculate GCD using repeated subtraction.

    This approach illustrates the classical idea behind
    the Euclidean algorithm.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        The greatest common divisor of a and b.

    Complexity for positive inputs:
        Time: O(max(a, b))
        Auxiliary Space: O(1)

    Example:
        >>> gcd_subtraction(48, 18)
        6
    """

    a, b = abs(a), abs(b)

    # Handle zero inputs to prevent an infinite loop.
    if a == 0:
        return b

    if b == 0:
        return a

    # Subtract the smaller number from the larger number.
    while a != b:

        if a > b:
            a -= b
        else:
            b -= a

    return a


# ============================================================
# 04. STEP-BY-STEP VISUALIZATION
# ============================================================

def gcd_visualize(a: int, b: int) -> int:
    """
    Display each iteration of the Euclidean algorithm.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        The greatest common divisor of a and b.
    """

    original_a, original_b = a, b
    a, b = abs(a), abs(b)

    step = 0

    print("=" * 60)
    print("EUCLIDEAN ALGORITHM — EXECUTION TRACE")
    print("=" * 60)

    print(f"\nCalculating GCD({original_a}, {original_b})\n")

    print(f"{'Step':<8}{'A':<12}{'B':<12}{'Remainder':<12}")

    print("-" * 60)

    while b != 0:

        step += 1
        remainder = a % b

        print(f"{step:<8}{a:<12}{b:<12}{remainder:<12}")

        a, b = b, remainder

    print("-" * 60)

    print(f"Total iterations : {step}")
    print(f"Greatest Common Divisor : {a}")

    print("=" * 60)

    return a


# ============================================================
# 05. MAIN PROGRAM
# ============================================================

def main() -> None:
    """
    Demonstrate different implementations of the
    Euclidean algorithm.
    """

    print("=" * 60)
    print("PG ALGORITHM LAB")
    print("Algorithm #001 — Euclidean Algorithm")
    print("=" * 60)

    # Example inputs.
    a = 48
    b = 18

    print(f"\nInput A : {a}")
    print(f"Input B : {b}")

    print("\nIMPLEMENTATION COMPARISON")
    print("-" * 60)

    print(f"Iterative Approach   : {gcd_iterative(a, b)}")
    print(f"Recursive Approach   : {gcd_recursive(a, b)}")
    print(f"Subtraction Approach : {gcd_subtraction(a, b)}")

    print()

    # Display step-by-step execution.
    gcd_visualize(a, b)

    # Additional examples.
    examples = [
        (48, 18),
        (100, 75),
        (17, 13),
        (25, 25),
        (0, 15),
        (0, 0),
        (-48, 18),
        (-48, -18),
        (123456, 789012),
        (1920, 1080),
    ]

    print("\nADDITIONAL EXAMPLES")
    print("-" * 60)

    print(f"{'A':<15}{'B':<15}{'GCD':<15}")

    print("-" * 60)

    for x, y in examples:

        result = gcd_iterative(x, y)

        print(f"{x:<15}{y:<15}{result:<15}")

    print("-" * 60)

    print("\nStay curious. Think deeply. Build openly.")


# ============================================================
# 06. ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()