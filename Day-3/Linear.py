
import numpy as np

arr = list(map(int, input("Enter matrix values: ").split()))
m = np.array(arr).reshape(3, 3)

det = np.linalg.det(m)
print("Determinant:", det)

# Check whether inverse exists
if abs(det) < 1e-10:
    print("Inverse does not exist")

else:
    inverse = np.linalg.inv(m)
    print("Inverse:\n", inverse)

    print("\nA x A inverse:")
    print(np.round(m @ inverse, 2))
