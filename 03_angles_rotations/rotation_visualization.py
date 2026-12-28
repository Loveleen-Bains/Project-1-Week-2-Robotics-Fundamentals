import numpy as np
import matplotlib.pyplot as plt

from rotation_matrices import rotate_points

def plot_rotation(original_points, rotated_points, angle_degrees):
    """
    Visualize original and rotated 2D points.
    """

    original_points = np.asarray(original_points)
    rotated_points = np.asarray(rotated_points)

    plt.figure(figsize=(8, 8))

    # Plot original shape
    plt.plot(
        np.append(original_points[:, 0], original_points[0, 0]),
        np.append(original_points[:, 1], original_points[0, 1]),
        "o--",
        label="Original Shape"
    )

    # Plot rotated shape
    plt.plot(
        np.append(rotated_points[:, 0], rotated_points[0, 0]),
        np.append(rotated_points[:, 1], rotated_points[0, 1]),
        "o-",
        label="Rotated Shape"
    )

            # Label original points with coordinates
    for i, point in enumerate(original_points):
        label = ["A", "B", "C", "D"][i]

        plt.annotate(
            f"{label} ({point[0]:.1f}, {point[1]:.1f})",
            (point[0], point[1]),
            xytext=(8, 8),
            textcoords="offset points",
            color="blue",
            fontsize=9,
            fontweight="bold"
        )

        # Label rotated points with coordinates
    for i, point in enumerate(rotated_points):
        label = ["A'", "B'", "C'", "D'"][i]

        plt.annotate(
            f"{label} ({point[0]:.1f}, {point[1]:.1f})",
            (point[0], point[1]),
            xytext=(8, -18),
            textcoords="offset points",
            color="darkorange",
            fontsize=9,
            fontweight="bold"
        )

    # Coordinate axes
    plt.axhline(0)
    plt.axvline(0)

    plt.title(f"2D Rotation: {angle_degrees} Degrees")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")

    plt.grid(True)
    plt.axis("equal")
    plt.legend()

    plt.show()


if __name__ == "__main__":

    points = np.array([
        [1, 1],
        [-1, 1],
        [-1, -1],
        [1, -1]
    ])

    angle_degrees = 90
    angle_radians = np.deg2rad(angle_degrees)

    rotated_points = rotate_points(points, angle_radians)

    plot_rotation(points, rotated_points, angle_degrees)