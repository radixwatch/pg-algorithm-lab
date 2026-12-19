
"""
Unit tests for the Euclidean Algorithm.

Project: pg-algorithm-lab
Module: Number Theory
Algorithm: Euclidean Algorithm

Run tests:
    python -m unittest test_euclidean_algorithm -v
"""

import unittest
import math
import random

from euclidean_algorithm import gcd


class TestEuclideanAlgorithm(unittest.TestCase):
    """Test suite for the Euclidean GCD algorithm."""

    def test_basic_cases(self):
        """Test ordinary positive integer inputs."""
        self.assertEqual(gcd(48, 18), 6)
        self.assertEqual(gcd(252, 105), 21)
        self.assertEqual(gcd(84, 30), 6)
        self.assertEqual(gcd(100, 75), 25)

    def test_coprime_numbers(self):
        """Test numbers whose GCD is 1."""
        self.assertEqual(gcd(17, 13), 1)
        self.assertEqual(gcd(35, 64), 1)
        self.assertEqual(gcd(7, 26), 1)

    def test_identical_numbers(self):
        """Test inputs with identical values."""
        self.assertEqual(gcd(10, 10), 10)
        self.assertEqual(gcd(100, 100), 100)
        self.assertEqual(gcd(1, 1), 1)

    def test_zero_inputs(self):
        """Test cases involving zero."""
        self.assertEqual(gcd(10, 0), 10)
        self.assertEqual(gcd(0, 10), 10)
        self.assertEqual(gcd(0, 0), 0)

    def test_negative_numbers(self):
        """Test negative integer inputs."""
        self.assertEqual(gcd(-48, 18), 6)
        self.assertEqual(gcd(48, -18), 6)
        self.assertEqual(gcd(-48, -18), 6)
        self.assertEqual(gcd(-10, 0), 10)

    def test_divisible_numbers(self):
        """Test when one number divides the other."""
        self.assertEqual(gcd(100, 25), 25)
        self.assertEqual(gcd(120, 40), 40)
        self.assertEqual(gcd(36, 12), 12)

    def test_large_numbers(self):
        """Test large integer inputs."""
        self.assertEqual(gcd(1234567890, 9876543210), 90)
        self.assertEqual(gcd(10**100, 10**80), 10**80)

    def test_fibonacci_numbers(self):
        """Test consecutive Fibonacci numbers."""
        self.assertEqual(gcd(89, 55), 1)
        self.assertEqual(gcd(144, 89), 1)
        self.assertEqual(gcd(832040, 514229), 1)

    def test_commutative_property(self):
        """Verify that gcd(a, b) equals gcd(b, a)."""
        test_cases = [
            (48, 18),
            (252, 105),
            (17, 13),
            (-48, 18),
            (0, 10),
        ]

        for a, b in test_cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(gcd(a, b), gcd(b, a))

    def test_divisibility_property(self):
        """Verify that the GCD divides both inputs."""
        test_cases = [
            (48, 18),
            (252, 105),
            (100, 75),
            (120, 84),
        ]

        for a, b in test_cases:
            with self.subTest(a=a, b=b):
                result = gcd(a, b)

                self.assertEqual(a % result, 0)
                self.assertEqual(b % result, 0)

    def test_euclidean_invariant(self):
        """Verify gcd(a, b) = gcd(b, a % b)."""
        test_cases = [
            (48, 18),
            (252, 105),
            (100, 75),
            (89, 55),
        ]

        for a, b in test_cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(
                    gcd(a, b),
                    gcd(b, a % b)
                )

    def test_scaling_property(self):
        """Verify gcd(k*a, k*b) = abs(k)*gcd(a, b)."""
        a, b = 48, 18

        for k in [-10, -1, 0, 1, 2, 5, 10]:
            with self.subTest(k=k):
                self.assertEqual(
                    gcd(k * a, k * b),
                    abs(k) * gcd(a, b)
                )

    def test_against_python_math_gcd(self):
        """Compare results with Python's built-in GCD."""
        rng = random.Random(42)

        for _ in range(1000):
            a = rng.randint(-1000000, 1000000)
            b = rng.randint(-1000000, 1000000)

            with self.subTest(a=a, b=b):
                self.assertEqual(
                    gcd(a, b),
                    math.gcd(a, b)
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
