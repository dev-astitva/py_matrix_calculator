import unittest
from fractions import Fraction

from functions.matrices import parse, serialize
from functions.operations import calculate, mul
from streamlit.testing.v1 import AppTest


class CalculatorTests(unittest.TestCase):
    def test_operations(self):
        a = parse("1 2;3 4")
        b = parse("2 0;1 2")
        expected = {
            "Addition": [[3, 2], [4, 6]],
            "Subtraction": [[-1, 2], [2, 2]],
            "Multiplication": [[4, 4], [10, 8]],
            "Transpose": [[1, 3], [2, 4]],
            "Trace": 5, "Determinant": -2,
            "Cofactor": [[4, -3], [-2, 1]],
            "Adjoint": [[4, -2], [-3, 1]],
            "Inverse": [[-2, 1], [1.5, -0.5]],
        }
        for op, answer in expected.items():
            with self.subTest(op=op):
                self.assertEqual(calculate(op, a, b), answer)

    def test_exact(self):
        a = parse("0, .003\n1/3\t4")
        self.assertEqual(parse(serialize(a)), a)
        self.assertEqual(mul(a, calculate("Inverse", a)), [[1, 0], [0, 1]])
        self.assertEqual(calculate("Inverse", [[3]]), [[Fraction(1, 3)]])
        self.assertEqual(calculate("Multiplication", [[1, 2]], [[2], [3]]), [[8]])

    def test_invalid(self):
        for raw in ("", "1 2;3", "1/0", "1,,2", "nan", "1 " * 11):
            self.assertRaises(ValueError, parse, raw)
        for op in ("Addition", "Multiplication", "Trace"):
            self.assertRaises(ValueError, calculate, op, [[1, 2]], [[1]])
        self.assertRaises(ValueError, calculate, "Inverse", [[1, 2], [2, 4]])

    def test_app(self):
        app = AppTest.from_file("../app.py").run()
        app.text_area(key="B").set_value("5").run()
        self.assertTrue(app.warning)
        app.selectbox[0].select("Inverse").run()
        app.text_area(key="A").set_value("0").run()
        self.assertIn("zero", app.warning[0].value)
        app.selectbox[0].select("Addition").run()
        self.assertEqual(app.text_area(key="B").value, "5")
        self.assertFalse(app.exception)
