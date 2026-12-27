import numpy as np

# 1. Create matrices
A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

print("Matrix A:")
print(A)

print("\nMatrix B:")
print(B)


# 2. Dimensions
print("\nShape of A:", A.shape)
print("Shape of B:", B.shape)


# 3. Matrix addition
print("\nA + B:")
print(A + B)


# 4. Matrix multiplication
print("\nA × B:")
print(A @ B)


# 5. Identity matrix
I = np.eye(2)

print("\nIdentity matrix:")
print(I)


# 6. Transpose
print("\nTranspose of A:")
print(A.T)


# 7. Inverse
A_inverse = np.linalg.inv(A)

print("\nInverse of A:")
print(A_inverse)


# 8. Verify inverse
print("\nA × A⁻¹:")
print(A @ A_inverse)
