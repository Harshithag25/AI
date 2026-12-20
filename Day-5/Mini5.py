import numpy as np
import pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

#User input
n= int(input("Enter number of students: "))
stu= []
for i in range(n):
    print(f"\n Enter details for student {i+1}: ")
    hours= int(input("Enter study hours: "))
    marks= int(input("Enter marks: "))
    age= int(input("Enter age: "))
    city= input("Enter city: ")

    stu.append([hours, marks, age, city]) 

data= pd.DataFrame(stu, columns= ['hours', 'marks', 'age', 'city'])
print(data)


#Handle missing values
numeric= ['hours', 'marks', 'age']
for col in numeric:
    data[col]= data[col].fillna(data[col]. mean())

data['city'] = data['city'].replace("", 'Unknown')


#Remove Duplicate Records
print("Before removing duplicates:", len(data))
data= data.drop_duplicates()
print("After removing duplicates:", len(data))


#Feature Engineering
data['MarksPerHour']= (data['marks'] / data['hours'] .replace(0, np.nan)).fillna(0) 


#Label Encoding
encoder= LabelEncoder()
data['cityEncoded'] = encoder.fit_transform(data['city']) 


#Feature Selection
x= data[['hours', 'age', 'cityEncoded']]
y= data['marks']


#Train-Test Split
x_train, x_test, y_train, y_test= train_test_split(x, y, test_size=0.2, random_state=42)


#Normalisation
for col in ['hours', 'age']:
    mini= x_train[col].min()
    maxi= x_train[col].max()

    if maxi != mini:

        x_train[col] = (
            (x_train[col] - mini) / (maxi - mini)
        )

        x_test[col] = (
            (x_test[col] - mini) / (maxi - mini)
        )


print("\nCleaned Data:")
print(data)

print("\nTraining Features:")
print(x_train)

print("\nTesting Features:")
print(x_test)

print("\nTraining Labels:")
print(y_train)

print("\nTesting Labels:")
print(y_test)