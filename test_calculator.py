"""Tests for calculator.py — run with: python test_calculator.py"""

import unittest

from calculator import evaluate, format_result


class TestEvaluate(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(evaluate("2 + 3"), 5)

    def test_subtraction(self):
        self.assertEqual(evaluate("10 - 4"), 6)

    def test_multiplication(self):
        self.assertEqual(evaluate("6 * 7"), 42)

    def test_division(self):
        self.assertEqual(evaluate("15 / 4"), 3.75)

    def test_floor_division(self):
        self.assertEqual(evaluate("15 // 4"), 3)

    def test_modulo(self):
        self.assertEqual(evaluate("15 % 4"), 3)

    def test_power(self):
        self.assertEqual(evaluate("2 ** 10"), 1024)

    def test_negative_numbers(self):
        self.assertEqual(evaluate("-5 + 3"), -2)

    def test_parentheses(self):
        self.assertEqual(evaluate("(2 + 3) * 4"), 20)

    def test_operator_precedence(self):
        self.assertEqual(evaluate("2 + 3 * 4"), 14)

    def test_floats(self):
        self.assertAlmostEqual(evaluate("0.1 + 0.2"), 0.3)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            evaluate("1 / 0")

    def test_invalid_expression(self):
        with self.assertRaises(ValueError):
            evaluate("2 +")

    def test_code_injection_blocked(self):
        with self.assertRaises(ValueError):
            evaluate("__import__('os')")


class TestFormatResult(unittest.TestCase):
    def test_whole_float_shown_as_int(self):
        self.assertEqual(format_result(5.0), "5")

    def test_fraction_kept(self):
        self.assertEqual(format_result(3.75), "3.75")


if __name__ == "__main__":
    unittest.main()
