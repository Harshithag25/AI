
import numpy as np

# Step 1: Dataset for 5 students
# Features: study hours, sleep hours, practice problems

X = np.array([
    [5, 7, 10],
    [6, 8, 15],
    [3, 6, 5],
    [8, 7, 20],
    [4, 8, 8]
])

# Actual performance scores
actual = np.array([60, 75, 45, 90, 55])

print("Feature Matrix:")
print(X)


# Step 2: Create weight vector
weights = np.array([5, 2, 1])

print("\nWeights:")
print(weights)


# Step 3: Calculate predictions using dot product
predicted = np.dot(X, weights)

# Step 4: Add bias
bias = 10

predicted = predicted + bias

print("\nPredicted Scores:")
print(predicted)


# Step 5: Calculate difference
difference = actual - predicted

print("\nDifference:")
print(difference)


# Step 6: Calculate Mean Squared Error
mse = np.mean(difference ** 2)

print("\nMean Squared Error:", mse)


# Step 7: Calculate L2 norm of weights
l2_norm = np.linalg.norm(weights)

print("\nL2 Norm of Weights:", l2_norm)


# Step 8: Calculate covariance matrix
covariance = np.cov(X, rowvar=False)

print("\nCovariance Matrix:")
print(covariance)


# Find eigenvalues and eigenvectors
eigenvalues, eigenvectors = np.linalg.eigh(covariance)

print("\nEigenvalues:")
print(eigenvalues)

print("\nEigenvectors:")
print(eigenvectors)
