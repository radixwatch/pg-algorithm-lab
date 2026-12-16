# 001 — Euclidean Algorithm

> "Hello, World!" — through mathematics.

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Category](https://img.shields.io/badge/Category-Number%20Theory-blue)
![Python](https://img.shields.io/badge/Python-3.x-yellow)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6-orange)
![Complexity](https://img.shields.io/badge/Time-O(log%20n)-purple)

One of the oldest known algorithms in human history is still
being used in modern computing today.

The Euclidean Algorithm demonstrates how a seemingly complex
mathematical problem can be solved through a remarkably simple
sequence of operations.

A perfect place to begin our journey into algorithms.

---

## Table of Contents

- [Overview](#overview)
- [A Little Bit of History](#a-little-bit-of-history)
- [Problem Statement](#problem-statement)
- [Mathematical Foundation](#mathematical-foundation)
- [How It Works](#how-it-works)
- [Algorithm Visualization](#algorithm-visualization)
- [Pseudocode](#pseudocode)
- [Implementation](#implementation)
- [Complexity Analysis](#complexity-analysis)
- [Test Cases](#test-cases)
- [Real-World Applications](#real-world-applications)
- [Interesting Facts](#interesting-facts)
- [Challenges](#challenges)
- [References](#references)

---

## Overview

| Attribute | Description |
|-----------|-------------|
| Algorithm | Euclidean Algorithm |
| Algorithm ID | 001 |
| Category | Mathematics |
| Subcategory | Number Theory |
| Difficulty | Beginner |
| Approach | Iterative and Recursive |
| Time Complexity | O(log(min(a, b))) for positive inputs |
| Auxiliary Space | O(1) iterative |
| Languages | Python, JavaScript |
| Historical Origin | Ancient Greece |
| First Known Documentation | Approximately 300 BCE |

### Learning Objectives

After exploring this algorithm, you should understand:

- The concept of Greatest Common Divisor (GCD).
- How the modulo operation works.
- How mathematical identities simplify computational problems.
- The difference between iteration and recursion.
- Basic algorithm complexity analysis.

---

## A Little Bit of History

Imagine solving a mathematical problem more than 2,000 years
before the invention of modern computers.

Around 300 BCE, the Greek mathematician Euclid documented a
method for finding the greatest common divisor of two numbers
in his mathematical work, *Elements*.

The original method relied on repeated subtraction.

Today, we can implement an equivalent method using the modulo
operator, making the computation considerably more efficient
for many inputs.

Despite its age, the Euclidean Algorithm remains a fundamental
part of modern number theory and computer science.

It is a beautiful reminder that great ideas can survive
thousands of years.

---

## Problem Statement

Given two integers `a` and `b`, find their Greatest Common
Divisor (GCD).

The Greatest Common Divisor is the largest positive integer
that divides both numbers without leaving a remainder.

### Example

**Input**

```text
a = 48
b = 18
```

**Factors of 48**

```text
1, 2, 3, 4, 6, 8, 12, 16, 24, 48
```

**Factors of 18**

```text
1, 2, 3, 6, 9, 18
```

**Common factors**

```text
1, 2, 3, 6
```

**Output**

```text
6
```

The largest common factor is 6.

Therefore:

$$
\gcd(48,18)=6
$$

But what happens when the numbers become extremely large?

Listing every factor becomes computationally expensive.

This is where the Euclidean Algorithm becomes useful.

---

## Mathematical Foundation

The algorithm is based on a simple mathematical identity:

$$
\gcd(a,b)=\gcd(b,a \bmod b)
$$

For non-negative integers where $b > 0$.

The process continues until:

$$
\gcd(a,0)=a
$$

### Why Does It Work?

According to the division algorithm:

$$
a=bq+r
$$

Where:

- $a$ is the dividend.
- $b$ is the divisor.
- $q$ is the quotient.
- $r$ is the remainder.

Rearranging the equation:

$$
r=a-bq
$$

If an integer divides both $a$ and $b$, it must also divide
$a-bq$, which is the remainder $r$.

Conversely, any integer that divides both $b$ and $r$ must
also divide $bq+r$, which is $a$.

Therefore, both pairs have exactly the same common divisors.

$$
\gcd(a,b)=\gcd(b,r)
$$

Each iteration reduces the size of the problem while
preserving its answer.

---

## How It Works

Let's calculate the GCD of 48 and 18.

### Step 1

$$
48=18\times2+12
$$

The remainder is 12.

Replace `(48, 18)` with `(18, 12)`.

### Step 2

$$
18=12\times1+6
$$

The remainder is 6.

Replace `(18, 12)` with `(12, 6)`.

### Step 3

$$
12=6\times2+0
$$

The remainder is zero.

The algorithm terminates.

### Result

$$
\boxed{\gcd(48,18)=6}
$$

### Execution Trace

| Iteration | a | b | a mod b |
|----------:|--:|--:|--------:|
| 1 | 48 | 18 | 12 |
| 2 | 18 | 12 | 6 |
| 3 | 12 | 6 | 0 |
| 4 | 6 | 0 | Stop |

The algorithm requires only three modulo operations.

---

## Algorithm Visualization

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Input a and b/]
    B --> C[Convert inputs to absolute values]
    C --> D{Is b equal to 0?}
    D -->|Yes| E[Return a]
    D -->|No| F[Calculate r = a mod b]
    F --> G[Set a = b]
    G --> H[Set b = r]
    H --> D
    E --> I([End])
```

### Example Execution

```mermaid
flowchart TD
    A["GCD(48, 18)"] -->|"48 mod 18 = 12"| B["GCD(18, 12)"]
    B -->|"18 mod 12 = 6"| C["GCD(12, 6)"]
    C -->|"12 mod 6 = 0"| D["GCD(6, 0)"]
    D --> E["Result = 6"]

    style E fill:#238636,color:#ffffff
```

---

## Pseudocode

### Iterative Approach

```text
FUNCTION GCD(a, b)

    a = ABS(a)
    b = ABS(b)

    WHILE b != 0
        remainder = a MOD b
        a = b
        b = remainder
    END WHILE

    RETURN a

END FUNCTION
```

### Recursive Approach

```text
FUNCTION GCD(a, b)

    a = ABS(a)
    b = ABS(b)

    IF b == 0
        RETURN a
    END IF

    RETURN GCD(b, a MOD b)

END FUNCTION
```

---

## Implementation

### Python — Iterative

```python
def gcd(a: int, b: int) -> int:
    """Calculate GCD using the iterative Euclidean algorithm."""

    a, b = abs(a), abs(b)

    while b != 0:
        a, b = b, a % b

    return a


print(gcd(48, 18))
```

### Python — Recursive

```python
def gcd_recursive(a: int, b: int) -> int:
    """Calculate GCD using the recursive Euclidean algorithm."""

    a, b = abs(a), abs(b)

    if b == 0:
        return a

    return gcd_recursive(b, a % b)


print(gcd_recursive(48, 18))
```

### JavaScript — Iterative

```javascript
function gcd(a, b) {
    a = Math.abs(a);
    b = Math.abs(b);

    while (b !== 0) {
        [a, b] = [b, a % b];
    }

    return a;
}

console.log(gcd(48, 18));
```

### JavaScript — Recursive

```javascript
function gcdRecursive(a, b) {
    a = Math.abs(a);
    b = Math.abs(b);

    if (b === 0) {
        return a;
    }

    return gcdRecursive(b, a % b);
}

console.log(gcdRecursive(48, 18));
```

### Expected Output

```text
6
```

### Source Files

| Language | Source Code |
|----------|-------------|
| Python | [euclidean_algorithm.py](./euclidean_algorithm.py) |
| JavaScript | [euclidean_algorithm.js](./euclidean_algorithm.js) |

### Running the Code

Python:

```bash
python euclidean_algorithm.py
```

JavaScript:

```bash
node euclidean_algorithm.js
```

---

## Complexity Analysis

### Time Complexity

$$
O(\log(\min(a,b)))
$$

For positive integer inputs, assuming constant-time arithmetic
operations.

The algorithm repeatedly reduces the problem size through
modulo operations.

The worst-case number of iterations occurs with consecutive
Fibonacci numbers.

### Space Complexity

| Approach | Auxiliary Space |
|----------|-----------------|
| Iterative | O(1) |
| Recursive | O(log(min(a, b))) |

The iterative approach uses a constant number of variables.

The recursive approach requires additional memory for the
function call stack.

### Comparison with Other Approaches

| Approach | Worst-Case Time | Auxiliary Space |
|----------|-----------------|-----------------|
| Brute Force | O(min(a, b)) | O(1) |
| Repeated Subtraction | O(max(a, b)) | O(1) |
| Euclidean Iterative | O(log(min(a, b))) | O(1) |
| Euclidean Recursive | O(log(min(a, b))) | O(log(min(a, b))) |

The comparison assumes positive integers and unit-cost
arithmetic operations.

---

## Test Cases

| No. | Input A | Input B | Expected GCD | Scenario |
|----:|--------:|--------:|-------------:|----------|
| 1 | 48 | 18 | 6 | Standard |
| 2 | 17 | 13 | 1 | Coprime numbers |
| 3 | 25 | 25 | 25 | Equal numbers |
| 4 | 0 | 15 | 15 | Zero input |
| 5 | 0 | 0 | 0 | Both zero |
| 6 | -48 | 18 | 6 | Negative input |
| 7 | -48 | -18 | 6 | Both negative |
| 8 | 123456 | 789012 | 12 | Larger numbers |
| 9 | 18 | 48 | 6 | Reversed input |
| 10 | 100 | 10 | 10 | Divisible numbers |

### Edge Cases and Assumptions

- Negative integers are converted to absolute values.
- GCD(a, 0) returns the absolute value of a.
- GCD(0, 0) returns 0 by programming convention.
- Inputs are assumed to be integers.
- JavaScript implementations assume safe integer inputs.

### Running Unit Tests

```bash
python -m unittest test_euclidean_algorithm.py
```

---

## Real-World Applications

### 1. Simplifying Fractions

Consider the fraction:

$$
\frac{48}{18}
$$

Since the GCD is 6, we can simplify it:

$$
\frac{48\div6}{18\div6}=\frac{8}{3}
$$

### 2. Equal Resource Distribution

Imagine a company organizing a training program with:

- 48 employees from the Technology division.
- 18 employees from the Human Capital division.

We want to create the maximum number of identical groups,
with equal representation from each division across groups.

$$
\gcd(48,18)=6
$$

We can create six groups, each consisting of:

- 8 Technology employees.
- 3 Human Capital employees.
- 11 employees in total.

### 3. Image Aspect Ratios

Consider an image with a resolution of 1920 × 1080 pixels.

$$
\gcd(1920,1080)=120
$$

Dividing both dimensions by 120 gives:

$$
1920:1080=16:9
$$

### 4. Cryptography

The Euclidean Algorithm helps determine whether two integers
are relatively prime.

Its extension, the Extended Euclidean Algorithm, is used to
calculate modular multiplicative inverses.

These concepts are fundamental to several cryptographic systems.

### 5. Scheduling and Synchronization

The GCD can be used to calculate the Least Common Multiple
(LCM), which helps determine when recurring events coincide.

For positive integers:

$$
\operatorname{lcm}(a,b)=\frac{a\times b}{\gcd(a,b)}
$$

For example, two processes that repeat every 12 and 18
minutes will coincide every 36 minutes if they start together.

---

## Interesting Facts

### An Algorithm Older Than Computers

The Euclidean Algorithm was documented more than 2,000 years
before electronic computers existed.

### Fibonacci Numbers Are Its Worst Case

Consecutive Fibonacci numbers produce particularly long
execution sequences relative to their size.

Try calculating:

```text
GCD(89, 55)
GCD(144, 89)
GCD(233, 144)
```

Observe how many iterations are required.

### Python Already Has a Built-In GCD

```python
import math

print(math.gcd(48, 18))
```

Implementing the algorithm ourselves helps us understand
the mathematics behind the convenience of a standard library.

### A Connection to Algorithm Analysis

In 1844, French mathematician Gabriel Lamé studied the
number of steps required by the Euclidean Algorithm.

His work is an early example of mathematical analysis
of algorithm efficiency.

---

## Challenges

Try extending this implementation through the following exercises.

### Beginner

- [ ] Calculate the GCD of three integers.
- [ ] Implement the repeated subtraction approach.
- [ ] Count the number of iterations.
- [ ] Print each intermediate calculation.
- [ ] Create a fraction simplifier.

### Intermediate

- [ ] Calculate the GCD of an array of integers.
- [ ] Implement the Least Common Multiple algorithm.
- [ ] Compare iterative and recursive execution times.
- [ ] Implement the Extended Euclidean Algorithm.
- [ ] Create an interactive HTML visualization.

### Advanced

- [ ] Implement the Binary GCD algorithm.
- [ ] Support arbitrary-precision integers in JavaScript.
- [ ] Prove the logarithmic iteration bound.
- [ ] Benchmark multiple GCD implementations.
- [ ] Investigate the relationship with continued fractions.

---

## References

- Euclid — *Elements*, Book VII, Propositions 1–2.
- Donald E. Knuth — *The Art of Computer Programming*, Volume 1.
- Thomas H. Cormen et al. — *Introduction to Algorithms*.
- [Euclidean Algorithm — Wikipedia](https://en.wikipedia.org/wiki/Euclidean_algorithm)
- [Euclidean Algorithm — CP-Algorithms](https://cp-algorithms.com/algebra/euclid-algorithm.html)
- [Python math.gcd Documentation](https://docs.python.org/3/library/math.html#math.gcd)

---

## Personal Notes

This is the first algorithm in my journey of rediscovering
mathematics and computer science.

I chose the Euclidean Algorithm because of its simplicity,
historical significance, and mathematical elegance.

There is something fascinating about writing a few lines
of code today that express an idea documented more than
two thousand years ago.

Technology evolves. Programming languages change.
Great mathematical ideas endure.

---

**Algorithm #001 of the Algorithm Lab**

[Back to Algorithm Lab](../../README.md) · Next: Prime Number Checker →

---

Made with curiosity by Pascal Gerardus Angriawan.