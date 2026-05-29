import unittest

import sympy as sp

from core.integrator import ProfessionalIntegrator
from core.microsoft_math_engine import MicrosoftMathEngine


class DoubleIntegrationRegressionTest(unittest.TestCase):
    def test_parse_natural_math_does_not_double_integrate(self):
        engine = MicrosoftMathEngine()
        x = sp.symbols('x')

        parsed = engine.parse_natural_math('integrate(x**2, x)')

        self.assertIsInstance(parsed, sp.Integral)

        result = ProfessionalIntegrator().integrate(parsed, x)

        self.assertEqual(result.result, sp.Integer(1) / 3 * x**3)


if __name__ == '__main__':
    unittest.main()
