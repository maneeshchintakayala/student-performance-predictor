import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
import matplotlib.pyplot as plt

data = pd.read_csv("student_data.csv")

X = data[['StudyHours', 'Attendance', 'SleepHours', 'PreviousScore']]
y = data['ExamScore']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

error = mean_absolute_error(y_test, predictions)

print("Mean Absolute Error:", error)

study_hours = 7
attendance = 85
sleep_hours = 7
previous_score = 80

predicted_score = model.predict([[study_hours, attendance, sleep_hours, previous_score]])

print("\nPredicted Exam Score:", round(predicted_score[0], 2))
plt.scatter(y_test, predictions)
plt.xlabel("Actual Scores")
plt.ylabel("Predicted Scores")
plt.title("Actual vs Predicted Exam Scores")
plt.show()