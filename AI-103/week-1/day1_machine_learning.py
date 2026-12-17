
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# 1. Load the dataset
iris = load_iris()

X = iris.data
y = iris.target

# 2. Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# 3. Create a machine learning model
model = DecisionTreeClassifier()

# 4. Train the model
model.fit(X_train, y_train)

# 5. Make predictions
predictions = model.predict(X_test)

# 6. Evaluate the model
accuracy = accuracy_score(y_test, predictions)

print("Model Accuracy:", accuracy)

# 7. Predict a new flower
new_flower = [[5.1, 3.5, 1.4, 0.2]]

result = model.predict(new_flower)

print("Predicted Flower:", iris.target_names[result[0]])
