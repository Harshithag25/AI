import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

#User input
n= int(input("Enter number of students: "))
study_hours= []
marks= []

for i in range(n):
    print(f" \n Student- {i+1}: ")

    hours= float(input("Enter study hours: "))
    score= float(input("Enter exam marks: "))
    study_hours.append(hours)
    marks.append(score) 


#Data into NumPy array
x= np.array(study_hours).reshape(-1, 1)
y= np.array(marks) 
print("Input Features: ", x)
print("Target Values: ", y)

#Split the data
x_train, x_test, y_train, y_test= train_test_split(x, y, test_size= 0.2, random_state=42)


#Linear Regression Model
linear= LinearRegression()


#Train the model
linear.fit(x_train, y_train)

#Display parameters
print("\n Weight: ", linear.coef_)
print("\n Bias: ", linear.intercept_)


#Predict on test data
y_pred= linear.predict(x_test)

print("Actual Marks: ", y_test)
print("Predicted Marks: ", y_pred)


#Evaluate the model
mse= mean_squared_error(y_test, y_pred)
r2= r2_score(y_test, y_pred)
print("\n Mean Squared Error:", mse)
print("\n R2 Score:", r2)


#Predict for new student
new_hours= float(input("Enter study hours for a new student: "))
new_student= np.array([[new_hours]])

prediction= linear.predict(new_student)
print("Predicted Marks: ", prediction[0]) 
