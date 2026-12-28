# Project 1 — Mobile Robot With Vision Tracking

### Week 02 | Robotics Fundamentals & Differential-Drive Simulator

A hands-on robotics engineering project exploring the mathematical and computational foundations of mobile robot motion, progressing toward a differential-drive robot simulator.

---

## 01. Project Roadmap

This repository is part of an eight-week engineering project focused on developing a mobile robot capable of perception, autonomous navigation, visual target tracking and obstacle avoidance.

![Project 1 — Complete Roadmap](docs/roadmap/project-1-overview-roadmap.png)

---

## 02. Week 2 — Robotics Fundamentals

**Theme:** Make the Robot Move

**Objective:** Develop the mathematical foundations required to understand robot motion, coordinate transformations and differential-drive kinematics.

![Week 2 — Detailed Roadmap](docs/roadmap/week-2-robotics-fundamentals-roadmap.png)

---

## 03. Learning & Implementation Progress

| No. | Topic | Theory | Implementation / Evidence | Status |
|---|---|---|---|---|
| 01 | Vectors | Completed | Python operations and visualization | Completed |
| 02 | Matrices | Completed | Python operations and visualization | Completed |
| 03 | Angles & Rotations | Completed | Angle utilities, 2D rotation matrices, vector/point rotation and labelled GUI visualization | Published: source + results |
| 04 | Coordinate Frames | Upcoming | — | Not started |
| 05 | Transformations | Upcoming | — | Not started |
| 06 | Differential-Drive Kinematics | Upcoming | — | Not started |
| 07 | Wheel & Robot Velocity | Upcoming | — | Not started |
| 08 | Robot Pose | Upcoming | — | Not started |
| 09 | Odometry | Upcoming | — | Not started |
| 10 | PID Control | Upcoming | — | Not started |
| 11 | Integration Task | Upcoming | — | Not started |

### Angles & Rotations — Implementation Summary

The Angles & Rotations topic has been implemented, tested and published in this Week 2 repository.

**`angle_operations.py`**
- Degree-to-radian and radian-to-degree conversion.
- Sine, cosine and tangent calculations.
- `atan2(y, x)` heading calculation from a 2D direction vector.
- Angle normalization to the interval [-π, π).

**`rotation_matrices.py`**
- Construction of a 2D counterclockwise rotation matrix.
- Rotation of a single 2D vector.
- Rotation of multiple 2D points around the origin.
- Validation that a vector has exactly two elements and that point arrays have shape (N, 2).

**`rotation_visualization.py`**
- Matplotlib visualization of original and rotated shapes.
- Coordinate axes, legend and point labels with their coordinates.
- Matplotlib GUI visualization verified with a 90° counterclockwise rotation and labelled vertex coordinates.

**Checks performed:** 90° converts to π/2 radians; `atan2(1, 1)` returns 45°; normalization maps 270° to −90°, −270° to 90°, and 900° to −180°; rotating [1, 0] by 0°, 45°, 90°, 180° and 270° preserves its unit magnitude; a four-point square rotates correctly by 90°.

> The Angles & Rotations source files and result screenshots are published in this repository. The GUI plot shows the original and 90° counterclockwise-rotated square with labelled coordinates.

---

## 04. Technical Stack

| Technology | Application |
|---|---|
| Python | Core implementation |
| NumPy | Numerical computing and matrix operations |
| Matplotlib | Mathematical visualization |
| Git & GitHub | Version control |
| Ubuntu / WSL | Development environment |

---

## 05. Repository Architecture

```text
Week_2/
│
├── 01_vectors/
│   ├── vector_operations.py
│   ├── vector_visualization.py
│   └── results/  # calculation and visualization screenshots
│
├── 02_matrices/
│   ├── matrix_operations.py
│   ├── matrix_visualization.py
│   └── results/  # calculation and visualization screenshots
│
├── 03_angles_rotations/
│   ├── angle_operations.py
│   ├── rotation_matrices.py
│   ├── rotation_visualization.py
│   └── results/  # calculation and rotation visualization screenshots
│
├── docs/
│   ├── roadmap/
│   │   ├── project-1-overview-roadmap.png
│   │   └── week-2-robotics-fundamentals-roadmap.png
│   └── reports/
│       └── angles-and-rotations.md
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 06. Results & Visual Evidence

Each topic has a dedicated implementation area and a `results/` directory for generated plots and experimental evidence. Published evidence includes `01_vectors/results/` (calculation and visualization screenshots), `02_matrices/results/` (calculation and visualization screenshots), and `03_angles_rotations/results/` (angle calculations, rotation-matrix calculations, and labelled rotation visualizations).

---

## 07. Getting Started

**Requirements:** Python 3, NumPy and Matplotlib.

Clone the repository and install its dependencies:

```bash
git clone https://github.com/Loveleen-Bains/Project-1-Week-2-Robotics-Fundamentals.git

cd Project-1-Week-2-Robotics-Fundamentals

python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

## 08. Project Context

Part of the larger **Project 1 — Mobile Robot With Vision Tracking** initiative.

**Main Project Repository:** [Project-1-Mobile-Robot-Vision](https://github.com/Loveleen-Bains/Project-1-Mobile-Robot-Vision)

---

*Understand the mathematics. Implement the logic. Simulate the motion. Build the robot.*

**Small Steps. Real Robots. Big Future.**