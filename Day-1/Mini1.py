import numpy as np

marks= list(map(int,input("Enter marks: ").split()))
arr= np.array(marks)

avg = np.mean(arr)

print("Marks: ", arr)
print("Average Marks: ", np.mean(arr))
print("Standard Deviation: ", np.std(arr))
print("Highest Marks: ", np.max(arr))
print("Lowest Marks: ", np.min(arr))

normal= (arr-avg) / np.std(arr)
print("Normalised Marks: ", normal)


if avg >= 90:
    print("Performance: Excellent")
elif avg >= 75:
    print("Performance: Very Good")
elif avg >= 60:
    print("Performance: Good")
elif avg >= 40:
    print("Performance: Average")
else:
    print("Performance: Fail")
