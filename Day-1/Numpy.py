#NumPy Operations

import numpy as np
arr= np.arange(1,21) 
print(arr) 

print("Mean: ", np.mean(arr))
print("Median: ", np.median(arr))
print("Maximum no: ", np.max(arr))
print("Minimum no: ", np.min(arr))
print("Variance: ", np.var(arr)) 
print("Standard Deviation: ", np.std(arr)) 


#Two Array Operations

a= list(map(int,input("Enter elements for a1: ").split()))
b= list(map(int,input("Enter elements for b1: ").split()))

a1= np.array(a)
b1= np.array(b)

if len(a1) != len(b1):
    print("Invalid")
else:
    print("Addition: ", a1+b1) 
    print("Subtraction: ", a1-b1) 
    print("Multiplication: ", a1*b1) 
    print("Division:", a1 / b1)

    