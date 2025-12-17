"""
This module provides functions for solving the 1D heat equation using the finite difference method.
"""

import numpy as np

def solve_heat_equation(length, time, nx, nt, alpha, initial_condition, boundary_conditions):
    """
    Solves the 1D heat equation using the finite difference method.

    Args:
        length (float): Length of the rod.
        time (float): Total time to simulate.
        nx (int): Number of spatial points.
        nt (int): Number of time steps.
        alpha (float): Thermal diffusivity.
        initial_condition (function): Function defining the initial temperature distribution.
        boundary_conditions (tuple): Tuple defining the boundary conditions (left, right).

    Returns:
        numpy.ndarray: 2D array representing the temperature distribution over time and space.
    """

    dx = length / (nx - 1)
    dt = time / (nt - 1)
    r = alpha * dt / (dx * dx)

    # Initialize temperature array
    u = np.zeros((nt, nx))

    # Initial condition
    u[0, :] = initial_condition(np.linspace(0, length, nx))

    # Boundary conditions
    u[:, 0] = boundary_conditions[0]
    u[:, -1] = boundary_conditions[1]

    # Finite difference method
    for n in range(0, nt - 1):
        for i in range(1, nx - 1):
            u[n+1, i] = u[n, i] + r * (u[n, i+1] - 2*u[n, i] + u[n, i-1])

    return u