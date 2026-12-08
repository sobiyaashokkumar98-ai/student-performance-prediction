import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

# Load dataset
data = pd.read_csv("student_data.csv")

# Input and Output
X = data[["Attendance", "Study_Hours", "Internal_Marks", "Assignment_Score"]]
y = data["Performance"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = DecisionTreeClassifier()
model.fit(X_train, y_train)

# Accuracy
accuracy = model.score(X_test, y_test)
print("Model Accuracy:", round(accuracy * 100, 2), "%")

# Sample Prediction
new_student = [[90, 5, 88, 90]]

prediction = model.predict(new_student)

print("Predicted Performance:", prediction[0])
