import numpy as np
from statistics import mode

data= []
print("Enter 10 students details: ")
for i in range(10):
    print("Student: ", i+1)

    hours= int(input("Enter study hours: "))
    marks= int(input("Enter student marks: "))
    extra= input("Enter classes attended (Yes/No): ").strip()

    if extra=='yes':
        extra=1
    else:
        extra=0

    data.append([hours,marks,extra])

data= np.array(data) 

hours= data[:,0]
marks= data[:, 1]
extra= data[:,2]

print("Mean: ", np.mean(marks))
print("Median: ", np.median(marks))
print("Mode: ", mode(marks))
print("Variance: ", np.var(marks))
print("Standard Deviation: ", np.std(marks))

q1= np.percentile(data, 25)
q2= np.percentile(data, 50)
q3= np.percentile(data, 75)
iqr= q3-q1
print("Inter Quartile Range: ", iqr)

lower= q1 - 1.5 * iqr
upper= q3 + 1.5 * iqr
outliers = data[(data < lower) | (data > upper)]
print(outliers)

passed= marks >= 40
p_pass= np.sum(passed) / len(marks)
print("Probability: ", p_pass)

extra_stu= extra == 1
p_pass_extra = np.sum(passed & extra_stu) / np.sum(extra_stu) 
print("P(Pass | Extra classes):", p_pass_extra)


high = marks >= 75

p_a = np.mean(high)
p_b = np.mean(extra_stu)

p_b_given_a = np.sum(high & extra_stu) / np.sum(high)

p_a_given_b = (p_b_given_a * p_a) / p_b

print("\nP(High performance | Extra classes):", p_a_given_b)


print("\nCovariance:")
print(np.cov(hours, marks))

print("\nCorrelation:")
print(np.corrcoef(hours, marks)) 