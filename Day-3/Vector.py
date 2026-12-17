import numpy as np

v1 = np.array(list(map(int,input("Enter vector 1 elements: ").split())))
v2 = np.array(list(map(int,input("Enter vector 2 elements: ").split())))
nums1 = list(map(int,input("Enter matrix 1 elements: ").split()))
nums2 = list(map(int,input("Enter matrix 2 elements: ").split()))

m1= np.array(nums1).reshape(3,3)
m2= np.array(nums2).reshape(3,3)

print("Matrix Addition: ", m1+m2)
print("Matrix Subtraction: ", m1-m2)
print("Vector Addition: ", v1+v2)
print("Vector Subtraction: ", v1-v2)

scalar= int(input("Enter value: "))
print("Scalar Multiplication of Vector 1:", scalar * v1)
print("Scalar Multiplication of Vector 2:", scalar * v2)

print("Scalar Multiplication of Matrix 1:\n", scalar * m1)
print("Scalar Multiplication of Matrix 2:\n", scalar * m2)

mag1= np.linalg.norm(v1)
mag2= np.linalg.norm(v2)
print("Magnitude of Vector 1:", mag1)
print("Magnitude of Vector 2:", mag2)


#Question-2

# 1. Element-wise multiplication
print("\nElement-wise Multiplication:")
print(m1 * m2)

# 2. Matrix multiplication
print("\nMatrix Multiplication:")
print(m1 @ m2)

# 3. Transpose of both matrices
print("\nTranspose of Matrix 1:")
print(m1.T)

print("\nTranspose of Matrix 2:")
print(m2.T)

# 4. Dot product of two vectors
print("\nDot Product:")
print(np.dot(v1, v2))
