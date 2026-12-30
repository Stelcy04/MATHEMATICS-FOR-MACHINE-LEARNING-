"""Animate a secant line approaching the tangent of f(x) = x^2 at x = 1."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter

x = np.linspace(-1, 3.2, 200)
a = 1.0
steps = np.concatenate([np.geomspace(2, 0.01, 40), np.full(12, 0.01)])

fig, ax = plt.subplots(figsize=(7, 4.5))


def draw(h):
    slope = ((a + h) ** 2 - a**2) / h
    ax.clear()
    ax.plot(x, x**2, label="f(x) = x²")
    ax.plot(x, a**2 + slope * (x - a), label="Secant line")
    ax.scatter([a, a + h], [a**2, (a + h) ** 2], zorder=3)
    ax.set(xlim=(-1, 3.2), ylim=(-2, 10), title=f"h = {h:.2f}   slope = {slope:.2f}")
    ax.legend(loc="upper left")
    ax.grid(alpha=0.3)


anim = FuncAnimation(fig, draw, frames=steps)
anim.save(Path(__file__).with_name("secant_to_tangent.gif"), writer=PillowWriter(fps=10), dpi=100)
