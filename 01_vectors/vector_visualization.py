
import numpy as np
import matplotlib.pyplot as plt

# Helper function to draw 2D vectors
def draw_vector(ax, start, vector, color, label):
    ax.quiver(
        start[0], start[1], vector[0], vector[1],
        angles="xy", scale_units="xy", scale=1,
        color=color, label=label, width=0.008
    )

# Helper function to format 2D plots
def setup_2d(ax, title, xlim, ylim):
    ax.set_title(title)
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.grid(True)
    ax.set_aspect("equal")
    ax.axhline(0, color="black", linewidth=0.6)
    ax.axvline(0, color="black", linewidth=0.6)
    ax.legend(fontsize=7)


fig = plt.figure(figsize=(15, 10))

# 1. VECTOR ADDITION: head-to-tail
ax = fig.add_subplot(2, 3, 1)
A = np.array([2, 5])
B = np.array([3, 1])

draw_vector(ax, [0, 0], A, "blue", "A = [2, 5]")
draw_vector(ax, A, B, "green", "B shifted to A's tip")
draw_vector(ax, [0, 0], A + B, "red", "A + B = [5, 6]")

setup_2d(ax, "1. Vector Addition", (-1, 7), (-1, 8))


# 2. VECTOR SUBTRACTION: tip of B to tip of A
ax = fig.add_subplot(2, 3, 2)

draw_vector(ax, [0, 0], A, "blue", "A = [2, 5]")
draw_vector(ax, [0, 0], B, "green", "B = [3, 1]")
draw_vector(ax, B, A - B, "red", "A - B = [-1, 4]")

setup_2d(ax, "2. Vector Subtraction", (-2, 5), (-1, 7))


# 3. SCALAR MULTIPLICATION
ax = fig.add_subplot(2, 3, 3)
C = np.array([2, 1])

draw_vector(ax, [0, 0], C, "blue", "A = [2, 1]")
draw_vector(ax, [0, 0], 2 * C, "red", "2A = [4, 2]")
draw_vector(ax, [0, 0], -C, "green", "-A = [-2, -1]")

setup_2d(ax, "3. Scalar Multiplication", (-4, 5), (-3, 4))


# 4. MAGNITUDE AND UNIT VECTOR
ax = fig.add_subplot(2, 3, 4)
D = np.array([3, 4])
unit_D = D / np.linalg.norm(D)

draw_vector(ax, [0, 0], D, "blue", "A = [3, 4]")
# Shift only for visibility; the unit vector's direction is unchanged.
draw_vector(ax, [-1, -1], unit_D, "green", "Unit vector (shifted)")

setup_2d(ax, "4. Magnitude & Unit Vector", (-2, 5), (-2, 6))
ax.text(-1.8, 4.8, f"|A| = {np.linalg.norm(D):.0f}\n"
        f"|unit A| = {np.linalg.norm(unit_D):.0f}", fontsize=8)


# 5. DOT PRODUCT: same, perpendicular and opposite directions
ax = fig.add_subplot(2, 3, 5)

P = np.array([3, 0])
Q = np.array([2, 0])
R = np.array([0, 2])
S = np.array([-2, 0])

draw_vector(ax, [0, 0], P, "blue", "A = [3, 0]")
draw_vector(ax, [0, 0], Q, "green", "Same: dot = 6")
draw_vector(ax, [0, 0], R, "orange", "Perpendicular: dot = 0")
draw_vector(ax, [0, 0], S, "purple", "Opposite: dot = -6")

setup_2d(ax, "5. Dot Product", (-3, 4), (-2, 3))


# 6. CROSS PRODUCT: 3D
ax = fig.add_subplot(2, 3, 6, projection="3d")

X = np.array([1, 0, 0])
Y = np.array([0, 1, 0])
Z = np.cross(X, Y)
origin = np.zeros(3)

ax.quiver(*origin, *X, color="blue", label="X direction")
ax.quiver(*origin, *Y, color="green", label="Y direction")
ax.quiver(*origin, *Z, color="red", label="X × Y = Z")

ax.set_title("6. Cross Product (3D)")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_xlim(0, 1.3)
ax.set_ylim(0, 1.3)
ax.set_zlim(0, 1.3)
ax.legend(fontsize=7)

plt.tight_layout()



# ==========================================
# ROBOT MOTION: POSITION, VELOCITY, ACCELERATION
# ==========================================

# Time in seconds
t = np.linspace(0, 10, 101)

# Initial conditions
p0 = np.array([0.0, 0.0])       # Initial position (m)
v0 = np.array([1.0, 0.5])       # Initial velocity (m/s)
acc = np.array([0.1, 0.05])     # Constant acceleration (m/s^2)

# Calculate motion over time
position = p0[:, None] + v0[:, None] * t + 0.5 * acc[:, None] * t**2
velocity = v0[:, None] + acc[:, None] * t

x = position[0]
y = position[1]
vx = velocity[0]
vy = velocity[1]

# Create a separate robot-motion figure
fig2, axes = plt.subplots(2, 2, figsize=(12, 9))

# 1. Robot trajectory and final motion vectors
ax = axes[0, 0]

ax.plot(x, y, label="Robot trajectory")
ax.scatter(x[0], y[0], color="green", label="Start")
ax.scatter(x[-1], y[-1], color="red", label="Final position")

# Position vector from the origin to the final location
draw_vector(
    ax, [0, 0], position[:, -1],
    "purple", "Final position vector"
)

# Draw velocity and acceleration at the final position.
# These arrows are scaled for visibility only.
final_p = position[:, -1]
final_v = velocity[:, -1]

ax.quiver(
    *final_p, *(final_v * 0.8),
    angles="xy", scale_units="xy", scale=1,
    color="blue", label="Velocity (scaled)"
)

ax.quiver(
    *final_p, *(acc * 4),
    angles="xy", scale_units="xy", scale=1,
    color="orange", label="Acceleration (scaled)"
)

ax.set_title("1. Robot Trajectory")
ax.set_xlabel("X position (m)")
ax.set_ylabel("Y position (m)")
ax.grid(True)
ax.set_aspect("equal")
ax.legend(fontsize=7)

# 2. Position over time
ax = axes[0, 1]
ax.plot(t, x, label="x position")
ax.plot(t, y, label="y position")

ax.set_title("2. Position vs Time")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Position (m)")
ax.grid(True)
ax.legend()

# 3. Velocity over time
ax = axes[1, 0]
ax.plot(t, vx, label="x velocity")
ax.plot(t, vy, label="y velocity")

ax.set_title("3. Velocity vs Time")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Velocity (m/s)")
ax.grid(True)
ax.legend()

# 4. Acceleration over time
ax = axes[1, 1]
ax.plot(t, np.full_like(t, acc[0]), label="x acceleration")
ax.plot(t, np.full_like(t, acc[1]), label="y acceleration")

ax.set_title("4. Acceleration vs Time")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Acceleration (m/s²)")
ax.grid(True)
ax.legend()

fig2.suptitle("2D Robot Motion", fontsize=15)
fig2.tight_layout()




# ==========================================
# DIFFERENTIAL-DRIVE ROBOT SIMULATION
# ==========================================

# Robot parameters
wheel_radius = 0.05       # metres
wheel_base = 0.30         # distance between wheels, metres

# Wheel angular velocities (rad/s)
left_wheel_speed = 8.0
right_wheel_speed = 10.0

# Convert wheel speeds into robot motion
robot_speed = (
    wheel_radius / 2
    * (right_wheel_speed + left_wheel_speed)
)

angular_velocity = (
    wheel_radius / wheel_base
    * (right_wheel_speed - left_wheel_speed)
)

print("\n--- Differential-Drive Robot ---")
print(f"Forward speed: {robot_speed:.3f} m/s")
print(f"Angular velocity: {angular_velocity:.3f} rad/s")

# Simulation settings
dt = 0.02
time = np.arange(0, 8 + dt, dt)

# Store robot state at every time step
x = np.zeros(len(time))
y = np.zeros(len(time))
theta = np.zeros(len(time))

# Initial pose: x=0, y=0, heading=0
for i in range(1, len(time)):
    # Update position using the previous heading
    x[i] = (
        x[i - 1]
        + robot_speed * np.cos(theta[i - 1]) * dt
    )

    y[i] = (
        y[i - 1]
        + robot_speed * np.sin(theta[i - 1]) * dt
    )

    # Update heading
    theta[i] = (
        theta[i - 1]
        + angular_velocity * dt
    )

# Create a separate figure
fig3, axes = plt.subplots(1, 3, figsize=(15, 5))

# Plot 1: Robot trajectory and heading
ax = axes[0]
ax.plot(x, y, label="Robot trajectory", color="blue")
ax.scatter(x[0], y[0], color="green", label="Start")
ax.scatter(x[-1], y[-1], color="red", label="End")

# Draw small arrows showing the robot's heading
for i in range(0, len(time), 50):
    ax.quiver(
        x[i], y[i],
        0.25 * np.cos(theta[i]),
        0.25 * np.sin(theta[i]),
        angles="xy",
        scale_units="xy",
        scale=1,
        color="orange",
        width=0.006
    )

ax.set_title("Robot Trajectory & Heading")
ax.set_xlabel("X position (m)")
ax.set_ylabel("Y position (m)")
ax.grid(True)
ax.axis("equal")
ax.legend(fontsize=8)

# Plot 2: Heading over time
ax = axes[1]
ax.plot(time, np.degrees(theta), color="purple")
ax.set_title("Robot Heading vs Time")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Heading (degrees)")
ax.grid(True)

# Plot 3: Wheel speeds
ax = axes[2]
ax.plot(
    time,
    np.full_like(time, left_wheel_speed),
    label="Left wheel",
    color="green"
)
ax.plot(
    time,
    np.full_like(time, right_wheel_speed),
    label="Right wheel",
    color="red"
)
ax.set_title("Wheel Angular Speeds")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Angular speed (rad/s)")
ax.grid(True)
ax.legend()

fig3.suptitle("Differential-Drive Robot Kinematics", fontsize=14)
fig3.tight_layout()

# Display all figures
plt.show()


