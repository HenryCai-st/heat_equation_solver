# Heat Equation Solver

This Python script solves the 1D heat equation using the finite difference method.

## Requirements

*   Python 3.x
*   NumPy

## Installation

1.  Clone the repository: `git clone [repository_url]`
2.  Install NumPy: `pip install numpy`
3.  optional: `pip install matplotlib` for visualization

## Usage

1.  Import the `solve_heat_equation` function from the `heat_equation` module.
2.  Define the parameters of the problem (length, time, number of spatial points, number of time steps, thermal diffusivity).
3.  Define the initial and boundary conditions as functions or values.
4.  Call the `solve_heat_equation` function to obtain the temperature distribution over time and space.

## Testing

```
python -m unittest tests/test_heat_equation.py
```