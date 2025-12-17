import unittest
import numpy as np
from heat_equation import solve_heat_equation

class TestHeatEquation(unittest.TestCase):

    def test_solve_heat_equation(self):
        # Define parameters
        length = 1.0
        time = 1.0
        nx = 10
        nt = 100
        alpha = 0.1

        # Define initial and boundary conditions
        def initial_condition(x):
            return np.sin(np.pi * x)

        boundary_conditions = (0.0, 0.0)

        # Solve the heat equation
        u = solve_heat_equation(length, time, nx, nt, alpha, initial_condition, boundary_conditions)

        # Check the shape of the result
        self.assertEqual(u.shape, (nt, nx))

        # Check some values (basic sanity check)
        self.assertAlmostEqual(u[0, 0], 0.0)
        self.assertAlmostEqual(u[0, -1], 0.0)

if __name__ == '__main__':
    unittest.main()