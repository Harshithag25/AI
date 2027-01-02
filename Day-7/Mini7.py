#House Price Prediction

# DAY 7 - Polynomial Regression and Model Evaluation

import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
from sklearn.model_selection import cross_val_score


# -----------------------------------
# 1. Create Dataset
# -----------------------------------

# House size in square feet
X = np.array([
    500, 600, 700, 800, 900,
    1000, 1100, 1200, 1300, 1400,
    1500, 1600, 1700, 1800, 1900,
    2000, 2100, 2200, 2300, 2500
]).reshape(-1, 1)

# House price in lakhs
y = np.array([
    15, 18, 22, 25, 30,
    34, 39, 44, 50, 56,
    63, 70, 78, 87, 96,
    106, 117, 129, 142, 170
])


# -----------------------------------
# 2. Split Dataset
# -----------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

print("Training Data:", X_train.shape)
print("Testing Data:", X_test.shape)


# -----------------------------------
# 3. Linear Regression
# -----------------------------------

linear_model = LinearRegression()

linear_model.fit(X_train, y_train)

linear_prediction = linear_model.predict(X_test)

print("\nLinear Regression Predictions:")
print(linear_prediction)


# -----------------------------------
# 4. Polynomial Regression
# -----------------------------------

poly = PolynomialFeatures(degree=2)

X_poly_train = poly.fit_transform(X_train)

X_poly_test = poly.transform(X_test)

poly_model = LinearRegression()

poly_model.fit(X_poly_train, y_train)

poly_prediction = poly_model.predict(X_poly_test)

print("\nPolynomial Regression Predictions:")
print(poly_prediction)


# -----------------------------------
# 5. Model Evaluation Function
# -----------------------------------

def evaluate_model(actual, predicted):

    mae = mean_absolute_error(actual, predicted)

    mse = mean_squared_error(actual, predicted)

    rmse = np.sqrt(mse)

    r2 = r2_score(actual, predicted)

    print("MAE:", round(mae, 2))
    print("MSE:", round(mse, 2))
    print("RMSE:", round(rmse, 2))
    print("R2 Score:", round(r2, 4))


# -----------------------------------
# 6. Evaluate Linear Model
# -----------------------------------

print("\nLinear Regression Evaluation")

evaluate_model(y_test, linear_prediction)


# -----------------------------------
# 7. Evaluate Polynomial Model
# -----------------------------------

print("\nPolynomial Regression Evaluation")

evaluate_model(y_test, poly_prediction)


# -----------------------------------
# 8. Calculate Residual Errors
# -----------------------------------

linear_residuals = y_test - linear_prediction

poly_residuals = y_test - poly_prediction

print("\nLinear Residuals:")
print(linear_residuals)

print("\nPolynomial Residuals:")
print(poly_residuals)


# -----------------------------------
# 9. Actual vs Predicted Values
# -----------------------------------

print("\nActual vs Predicted Prices")

for i in range(len(y_test)):

    print(
        "Actual:", y_test[i],
        "| Linear:", round(linear_prediction[i], 2),
        "| Polynomial:", round(poly_prediction[i], 2)
    )


# -----------------------------------
# 10. Cross Validation
# -----------------------------------

linear_scores = cross_val_score(
    linear_model,
    X,
    y,
    cv=5,
    scoring="neg_mean_squared_error"
)

poly_scores = cross_val_score(
    poly_model,
    poly.fit_transform(X),
    y,
    cv=5,
    scoring="neg_mean_squared_error"
)

print("\nLinear Cross Validation MSE:")
print(-linear_scores.mean())

print("\nPolynomial Cross Validation MSE:")
print(-poly_scores.mean())


# -----------------------------------
# 11. Visualize Linear Regression
# -----------------------------------

X_graph = np.linspace(500, 2500, 100).reshape(-1, 1)

linear_graph = linear_model.predict(X_graph)

plt.scatter(X, y, label="Actual Data")

plt.plot(
    X_graph,
    linear_graph,
    label="Linear Regression"
)

plt.xlabel("House Size (sq.ft)")
plt.ylabel("Price (Lakhs)")
plt.title("Linear Regression")
plt.legend()
plt.grid(True)
plt.show()


# -----------------------------------
# 12. Visualize Polynomial Regression
# -----------------------------------

X_graph_poly = poly.transform(X_graph)

poly_graph = poly_model.predict(X_graph_poly)

plt.scatter(X, y, label="Actual Data")

plt.plot(
    X_graph,
    poly_graph,
    label="Polynomial Regression"
)

plt.xlabel("House Size (sq.ft)")
plt.ylabel("Price (Lakhs)")
plt.title("Polynomial Regression")
plt.legend()
plt.grid(True)
plt.show()


# -----------------------------------
# 13. Compare Both Models
# -----------------------------------

linear_mse = mean_squared_error(
    y_test,
    linear_prediction
)

poly_mse = mean_squared_error(
    y_test,
    poly_prediction
)

print("\nModel Comparison")

print("Linear MSE:", round(linear_mse, 2))

print("Polynomial MSE:", round(poly_mse, 2))

if linear_mse < poly_mse:

    print("Better model on test data: Linear Regression")

else:

    print("Better model on test data: Polynomial Regression")


# -----------------------------------
# 14. Accept User Input
# -----------------------------------

print("\nHouse Price Prediction System")

size = float(input("Enter house size in sq.ft: "))

user_input = np.array([[size]])

# Linear prediction
linear_result = linear_model.predict(user_input)

# Polynomial prediction
user_poly = poly.transform(user_input)

poly_result = poly_model.predict(user_poly)

print("\nPredicted House Prices")

print(
    "Linear Regression Price:",
    round(linear_result[0], 2),
    "Lakhs"
)

print(
    "Polynomial Regression Price:",
    round(poly_result[0], 2),
    "Lakhs"
)