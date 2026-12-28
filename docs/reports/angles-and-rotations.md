# Week 2 — Angles & Rotations

## Objective

Implement reusable angle utilities and 2D rotation operations, then inspect the effect of a counterclockwise rotation using a Matplotlib GUI visualization.

## Implementation

### Angle operations

The local `angle_operations.py` implementation covers:

- Degree-to-radian conversion with NumPy.
- Radian-to-degree conversion with NumPy.
- Sine, cosine and tangent calculations.
- Heading calculation from a 2D direction vector using `atan2(y, x)`.
- Angle normalization to the half-open interval `[-π, π)`.

### Rotation matrices

The local `rotation_matrices.py` implementation covers:

- Construction of the standard 2D counterclockwise rotation matrix:

  `R(θ) = [[cos(θ), -sin(θ)], [sin(θ), cos(θ)]]`

- Rotation of one 2D vector using matrix multiplication.
- Rotation of multiple 2D points around the origin.
- Basic input-shape validation for vectors and point arrays.

### Visualization

The local `rotation_visualization.py` script uses Matplotlib to display the original and rotated square on a Cartesian plane. The plot includes coordinate axes, a legend, and labels for the original and rotated vertices with their coordinates.

## Verification performed

| Check | Observed result |
|---|---|
| Convert 90° to radians and back | `1.5707963267948966` radians; converts back to `90.0°` |
| Trigonometry at 45° | sine ≈ `0.7071`, cosine ≈ `0.7071`, tangent ≈ `1.0` |
| Heading for direction `(x=1, y=1)` | `0.785398...` radians = `45°` |
| Normalize 270° | `-90°` |
| Normalize -270° | `90°` |
| Normalize 900° | `-180°` |
| Rotate `[1, 0]` by 0°, 45°, 90°, 180°, 270° | Correct directions; magnitude remained `1.0` for all five tests |
| Rotate four square vertices by 90° | Coordinates matched the expected 90° counterclockwise rotation |

## Key learning

A 2D rotation changes a vector's direction while preserving its magnitude. A positive angle in the implemented convention rotates counterclockwise. The square visualization also demonstrates that a symmetric shape can occupy the same overall outline after rotation even though its labelled vertices change positions.

## Evidence and publication status

The Matplotlib GUI plot was displayed and inspected in the local development environment. A screenshot is retained by the learner. The source files and screenshot have not yet been uploaded to this GitHub repository; the README therefore identifies this work as locally implemented with Git synchronization pending.

## Next topic

Coordinate frames: distinguish the fixed world frame from a robot-attached frame and learn to express points and directions relative to each frame.