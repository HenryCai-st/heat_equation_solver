from heat_equation import solve_heat_equation
import numpy as np
import matplotlib.pyplot as plt

# Define parameters
length = 1.0
time = 1.0
nx = 50
nt = 1000
alpha = 0.1

# Define initial and boundary conditions
def initial_condition(x):
    return np.sin(np.pi * x)

boundary_conditions = (0.0, 0.0)

# Solve the heat equation
u = solve_heat_equation(length, time, nx, nt, alpha, initial_condition, boundary_conditions)

# Plot the results
plt.imshow(u, extent=[0, length, time, 0], aspect='auto')
plt.colorbar()
plt.xlabel("Position")
plt.ylabel("Time")
plt.title("1D Heat Equation Solution")
plt.show()