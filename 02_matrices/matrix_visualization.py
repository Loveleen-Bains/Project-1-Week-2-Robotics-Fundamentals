import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# 1. Matrix Heatmap
# ============================================================

A = np.array([
    [1, 2],
    [3, 4]
])

plt.figure(figsize=(5, 4))

plt.imshow(A)

plt.colorbar(label="Value")
plt.title("Matrix A")

plt.xticks([0, 1], ["Column 1", "Column 2"])
plt.yticks([0, 1], ["Row 1", "Row 2"])

for i in range(A.shape[0]):
    for j in range(A.shape[1]):
        plt.text(
            j,
            i,
            A[i, j],
            ha="center",
            va="center"
        )



# ============================================================
# 2. 2D Matrix Transformation
# ============================================================

points = np.array([
    [0, 2, 2, 0, 0],
    [0, 0, 1, 2, 0]
])

theta = np.radians(90)

R = np.array([
    [np.cos(theta), -np.sin(theta)],
    [np.sin(theta),  np.cos(theta)]
])

rotated_points = R @ points

plt.figure(figsize=(6, 6))

plt.plot(
    points[0],
    points[1],
    marker="o",
    label="Original"
)

plt.plot(
    rotated_points[0],
    rotated_points[1],
    marker="o",
    label="Rotated"
)

plt.axhline(0)
plt.axvline(0)

plt.xlabel("X")
plt.ylabel("Y")

plt.title("2D Matrix Transformation: 90° Rotation")

plt.grid(True)
plt.axis("equal")
plt.legend()




# ============================================================
# 3. Robot Coordinate Frame Transformation
# ============================================================

theta = np.radians(45)

R = np.array([
    [np.cos(theta), -np.sin(theta)],
    [np.sin(theta),  np.cos(theta)]
])

# Original robot coordinate axes
x_axis = np.array([1, 0])
y_axis = np.array([0, 1])

# Rotate the coordinate axes
x_rotated = R @ x_axis
y_rotated = R @ y_axis


fig, ax = plt.subplots(figsize=(6, 6))


# Original X axis
ax.quiver(
    0, 0,
    x_axis[0], x_axis[1],
    angles="xy",
    scale_units="xy",
    scale=1,
    color="blue",
    label="Original X"
)


# Original Y axis
ax.quiver(
    0, 0,
    y_axis[0], y_axis[1],
    angles="xy",
    scale_units="xy",
    scale=1,
    color="green",
    label="Original Y"
)


# Rotated X axis
ax.quiver(
    0, 0,
    x_rotated[0], x_rotated[1],
    angles="xy",
    scale_units="xy",
    scale=1,
    color="red",
    label="Rotated X"
)


# Rotated Y axis
ax.quiver(
    0, 0,
    y_rotated[0], y_rotated[1],
    angles="xy",
    scale_units="xy",
    scale=1,
    color="orange",
    label="Rotated Y"
)


# Coordinate axes
ax.axhline(0)
ax.axvline(0)

# Force the correct viewing range
ax.set_xlim(-1.2, 1.2)
ax.set_ylim(-1.2, 1.2)

ax.set_xlabel("X")
ax.set_ylabel("Y")

ax.set_title("Robot Coordinate Frame Rotation")

ax.grid(True)
ax.set_aspect("equal")

ax.legend()

plt.tight_layout()
plt.show()