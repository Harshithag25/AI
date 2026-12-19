
import numpy as np

# Function to calculate average
def calculate_average(marks):
    return np.mean(marks)


# Function to assign grade
def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# Function to check pass/fail
def check_result(marks):
    if all(mark >= 40 for mark in marks):
        return "PASS"
    else:
        return "FAIL"


# Get number of students
n = int(input("Enter number of students: "))

if n <= 0:
    raise ValueError("Number of students must be positive")

students = {}
marks_data = []

# Input student information
for i in range(n):
    print(f"\nStudent {i + 1}")

    name = input("Enter student name: ")

    marks = list(map(float, input(
        "Enter marks in 3 subjects: "
    ).split()))

    if len(marks) != 3 or any(m < 0 or m > 100 for m in marks):
        raise ValueError("Enter exactly 3 marks between 0 and 100")

    marks_data.append(marks)

    # Store student details in dictionary
    students[name] = marks


# Convert marks into NumPy array
arr = np.array(marks_data)

print("\n========== STUDENT REPORT ==========")

# Process every student using loop
for i, (name, marks) in enumerate(students.items()):

    average = calculate_average(marks)
    grade = calculate_grade(average)
    result = check_result(marks)

    students[name] = {
        "marks": marks,
        "average": average,
        "grade": grade,
        "result": result
    }

    print(f"\nName: {name}")
    print(f"Marks: {marks}")
    print(f"Average: {average:.2f}")
    print(f"Grade: {grade}")
    print(f"Result: {result}")


# Subject-wise averages
subject_averages = np.mean(arr, axis=0)

print("\n========== CLASS ANALYSIS ==========")

print("Subject 1 Average:", subject_averages[0])
print("Subject 2 Average:", subject_averages[1])
print("Subject 3 Average:", subject_averages[2])


# Find class topper based on average
topper_index = np.argmax(np.mean(arr, axis=1))
topper_name = list(students.keys())[topper_index]

print("\nClass Topper:", topper_name)
print("Topper Average:", students[topper_name]["average"])


# Overall class average
print("Class Average:", np.mean(arr))
