
import numpy as np

# Define two 2D vectors
A = np.array([2, 5])
B = np.array([3, 1])

# 1. Magnitude
print("Magnitude of A:", np.linalg.norm(A))

# 2. Unit vector
unit_A = A / np.linalg.norm(A)
print("Unit vector of A:", unit_A)

# 3. Vector addition
print("A + B:", A + B)

# 4. Vector subtraction
print("A - B:", A - B)

# 5. Scalar multiplication
print("2 * A:", 2 * A)

# 6. Dot product
print("A dot B:", np.dot(A, B))
