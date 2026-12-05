"""
Plot a Math Formula
Janae Mireles
Program that uses matplotlib to plot one of your favorite math formulas. Examples include a circle, a sine wave, or a spiral.
December 4th, 2026
"""

import matplotlib.pyplot as plt
import math

x = []
y = []

for i in range(-50, 51):
    x.append(i)
    y.append(math.pow(i, 2) - 4 * i + 3)  

plt.plot(x, y, color='blue', linestyle='-', linewidth=2)

plt.title("Plot of Quadratic Functions")
plt.xlabel("X-Axis")
plt.ylabel("Y-Axis")

plt.grid(True)
plt.savefig("parabola.png")
plt.show()