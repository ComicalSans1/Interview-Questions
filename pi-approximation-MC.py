import matplotlib.pyplot as plt
import numpy as np

center_x, center_y = 0, 0
radius = 1
n_points = 10000

def distance(p1, p2):
    return ((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)**0.5

def inside_square(x, y):
    return True if (np.abs(x) < radius and y < radius) else False
    
def inside_circle(x, y):
    center = (center_x, center_y)
    return True if distance(center, (x, y)) < 1 else False

inside = []
outside = []

xs = [np.random.random() for i in range(n_points)]
ys = [i for i in np.linspace(0, 1, n_points)]

for (x, y) in zip(xs, ys): 
    if inside_square(x, y):
        if inside_circle(x, y):
            inside.append((x, y))
        else:
            outside.append((x, y))

def plot_circle():
    def plot_point(p, color):
        plt.plot(p[0], p[1], '.', color=color)
    for p in inside:
        plot_point(p, "blue")
    for p1 in outside:
        plot_point(p1, "black")

plot_circle()
plt.axis('equal');

pi = len(inside) / len(outside)
print(f"Pi approximation using {n_points} samples: {pi}")