#Matrix

import numpy as np
nums= list(map(int,input("Enter elements for matrix: ").split()))
arr= np.array(nums).reshape(3,3) 

print("Matrix: ", arr)
print("Shape: ", arr.shape)
print("Dimensions: ", arr.ndim)
print("First Row: ", arr[0])
print("Second Column: ", arr[:,1])


#Normalise an array
a= list(map(int,input("Enter numbers: ").split()))
m= np.mean(a)
std= np.std(a)

normal= (a-m) / std
print("Mean: ", m)
print("Standard Deviation: ", std)
print("Normalised Array: ", normal) 