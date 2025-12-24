import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

a = 2
b = 2

def f(n):
    return n

BASE_THRESHOLD = 1

def recurrence_cost(n):
    if n <= BASE_THRESHOLD:
        return 1
    return a * recurrence_cost(n // b) + f(n)

n_values = [2**i for i in range(1, 9)]
T_values = [recurrence_cost(n) for n in n_values]

fig, ax = plt.subplots()
ax.set_xlim(0, len(n_values))
ax.set_ylim(0, max(T_values) * 1.1)
ax.set_xlabel("Input Size Index (n = 2^k)")
ax.set_ylabel("T(n)")
ax.set_title("Complexity Growth Animation for Recurrence Relations")

line, = ax.plot([], [], marker='o')

def update(frame):
    x = list(range(frame + 1))
    y = T_values[:frame + 1]
    line.set_data(x, y)
    return line,

ani = FuncAnimation(fig, update, frames=len(n_values), interval=800)

plt.show()
