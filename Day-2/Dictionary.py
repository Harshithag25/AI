stu = {}

n = int(input("Enter number of students: "))
for i in range(n):
    name = input(f"\nEnter student {i+1} name: ")

    marks = list(map(int, input("Enter 3 subject marks: ").split()))

    stu[name] = marks

avg= {}
for name, marks in stu.items():
    avg= sum(marks) / len(marks)
    avg[name] = marks
    print("Average Marks: ", avg)


top= max(avg, key= avg.get)
print("Topper: ", top)
print("Highest Average: ", avg[top])


for name, avg in avg.items():
    if avg > 80:
        print(name ,':', avg)


for name, marks in stu.items():
    unique = set(marks)
    print(name, ':', unique)


stu_averages = [
    sum(marks) / len(marks)
    for marks in stu.values()
]
print("\nStudent Averages List:", stu_averages)