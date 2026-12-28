
import numpy as np


def degrees_to_radians(degrees):
    """Convert an angle from degrees to radians."""
    return np.deg2rad(degrees)


def radians_to_degrees(radians):
    """Convert an angle from radians to degrees."""
    return np.rad2deg(radians)


def calculate_trigonometry(angle_radians):
    """Calculate sine, cosine and tangent of an angle."""
    return {
        "sine": np.sin(angle_radians),
        "cosine": np.cos(angle_radians),
        "tangent": np.tan(angle_radians)
    }


def calculate_angle(y, x):
    """Calculate an angle using atan2, returned in radians."""
    return np.arctan2(y, x)

def normalize_angle(angle_radians):
    """Normalize an angle to the range [-pi, pi)."""
    return (angle_radians + np.pi) % (2 * np.pi) - np.pi

if __name__ == "__main__":
    # 1. Degree and radian conversion
    angle_degrees = 90
    angle_radians = degrees_to_radians(angle_degrees)

    print("DEGREE-RADIAN CONVERSION")
    print("Degrees:", angle_degrees)
    print("Radians:", angle_radians)
    print("Converted back:", radians_to_degrees(angle_radians))

    # 2. Trigonometric calculations
    test_angle = np.pi / 4
    trig = calculate_trigonometry(test_angle)

    print("\nTRIGONOMETRY")
    print("Angle: 45 degrees")
    print("Sine:", trig["sine"])
    print("Cosine:", trig["cosine"])
    print("Tangent:", trig["tangent"])

    # 3. Calculate heading using atan2
    y = 1
    x = 1
    heading = calculate_angle(y, x)

    print("\nHEADING CALCULATION")
    print("Direction vector:", (x, y))
    print("Heading in radians:", heading)
    print("Heading in degrees:", radians_to_degrees(heading))

    # 4. Angle normalization
    print("\nANGLE NORMALIZATION")

    test_angles = [
        3 * np.pi / 2,   # 270 degrees
        -3 * np.pi / 2,  # -270 degrees
        5 * np.pi        # 900 degrees
    ]

    for angle in test_angles:
        normalized = normalize_angle(angle)

        print("Original:", radians_to_degrees(angle), "degrees")
        print("Normalized:", radians_to_degrees(normalized), "degrees")
        print()