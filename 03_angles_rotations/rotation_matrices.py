import numpy as np


def rotation_matrix(angle_radians):
    """
    Create a 2D rotation matrix.

    Positive angles rotate counterclockwise.
    """
    cosine = np.cos(angle_radians)
    sine = np.sin(angle_radians)

    return np.array([
        [cosine, -sine],
        [sine, cosine]
    ])

def rotate_vector(vector, angle_radians):
    """
    Rotate a 2D vector using a rotation matrix.
    """
    vector = np.asarray(vector, dtype=float)

    if vector.shape != (2,):
        raise ValueError("Vector must contain exactly two elements (x, y).")

    rotation = rotation_matrix(angle_radians)

    return rotation @ vector

def rotate_points(points, angle_radians):
    """
    Rotate multiple 2D points around the origin.

    points must have shape (N, 2).
    """
    points = np.asarray(points, dtype=float)

    if points.ndim != 2 or points.shape[1] != 2:
        raise ValueError("Points must have shape (N, 2).")

    rotation = rotation_matrix(angle_radians)

    return (rotation @ points.T).T


if __name__ == "__main__":

    # Test 1: Rotate a single vector at different angles
    vector = [1, 0]
    test_angles = [0, 45, 90, 180, 270]

    print("SINGLE VECTOR ROTATION")

    for angle in test_angles:
        angle_radians = np.deg2rad(angle)
        rotated = rotate_vector(vector, angle_radians)

        print(f"\nRotation: {angle} degrees")
        print("Rotated vector:", np.round(rotated, 4))
        print("Magnitude:", np.linalg.norm(rotated))

    # Test 2: Rotate four points forming a square
    points = np.array([
        [1, 1],
        [-1, 1],
        [-1, -1],
        [1, -1]
    ])

    angle_radians = np.deg2rad(90)

    rotated_points = rotate_points(points, angle_radians)

    print("\n\nMULTIPLE POINT ROTATION")
    print("Original points:")
    print(points)

    print("\nRotated points (90 degrees):")
    print(np.round(rotated_points, 4))