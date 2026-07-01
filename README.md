# 🎓 Student Exam Score Prediction using Machine Learning

A Machine Learning project that predicts a student's **exam score** based on factors such as **study hours, attendance, sleep hours, and previous academic performance** using **Linear Regression**.

---

# 📌 Project Overview

Student performance depends on various factors such as study habits, attendance, sleep schedule, and previous academic achievements. This project uses **Linear Regression**, a supervised machine learning algorithm, to predict a student's exam score based on these features.

The project also evaluates the model's performance using **Mean Absolute Error (MAE)** and visualizes the prediction results using **Matplotlib**.

---

# ✨ Features

- ✅ Load student dataset from CSV
- ✅ Data preprocessing using Pandas
- ✅ Split dataset into training and testing sets
- ✅ Train a Linear Regression model
- ✅ Predict student exam scores
- ✅ Calculate Mean Absolute Error (MAE)
- ✅ Visualize Actual vs Predicted Scores
- ✅ Simple and beginner-friendly implementation

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Pandas | Data Processing |
| Scikit-learn | Machine Learning |
| Matplotlib | Data Visualization |

---

# 📂 Project Structure

```
Student-Exam-Score-Prediction/
│
├── exam_score_prediction.py
├── student_data.csv
├── README.md
└── screenshots/
    ├── dataset.png
    └── prediction_graph.png
```

---

# 📊 Dataset

The project uses a CSV dataset containing student-related information.

### Features Used

| Feature | Description |
|----------|-------------|
| StudyHours | Number of study hours per day |
| Attendance | Attendance percentage |
| SleepHours | Average sleep hours per day |
| PreviousScore | Previous exam score |
| ExamScore | Target variable (Final Exam Score) |

Example:

| StudyHours | Attendance | SleepHours | PreviousScore | ExamScore |
|------------|------------|------------|---------------|-----------|
| 6 | 90 | 7 | 82 | 86 |
| 4 | 80 | 6 | 70 | 73 |

---

# 🤖 Machine Learning Algorithm

## Linear Regression

Linear Regression is a supervised machine learning algorithm used to predict continuous numerical values.

In this project, it learns the relationship between:

- Study Hours
- Attendance
- Sleep Hours
- Previous Score

and predicts the student's final **Exam Score**.

---

# ⚙️ Project Workflow

1. Load the student dataset.
2. Select input features and target variable.
3. Split the dataset into training and testing sets.
4. Train the Linear Regression model.
5. Predict exam scores for the test data.
6. Evaluate model performance using Mean Absolute Error (MAE).
7. Predict the score for a new student.
8. Visualize Actual vs Predicted Scores.

---

# ▶️ Installation

## Step 1

Clone the repository

```bash
git clone https://github.com/yourusername/Student-Exam-Score-Prediction.git
```

## Step 2

Navigate into the project

```bash
cd Student-Exam-Score-Prediction
```

## Step 3

Install required libraries

```bash
pip install pandas scikit-learn matplotlib
```

## Step 4

Run the project

```bash
python exam_score_prediction.py
```

---

# ▶️ Usage

The model predicts the exam score using the following sample values:

| Feature | Value |
|----------|------:|
| Study Hours | 7 |
| Attendance | 85 |
| Sleep Hours | 7 |
| Previous Score | 80 |

Example Output:

```text
Mean Absolute Error: 2.31

Predicted Exam Score: 84.75
```

A scatter plot comparing **Actual Scores** and **Predicted Scores** is also displayed.

---

# 📈 Output Visualization

The application generates a scatter plot showing:

- Actual Exam Scores
- Predicted Exam Scores

This visualization helps evaluate how closely the predictions match the actual values.

---

# 🔄 Project Workflow Diagram

```
Start Program
        │
        ▼
Load Dataset
        │
        ▼
Select Features & Target
        │
        ▼
Split Dataset
        │
        ▼
Train Linear Regression Model
        │
        ▼
Predict Test Data
        │
        ▼
Calculate Mean Absolute Error
        │
        ▼
Predict New Student Score
        │
        ▼
Display Scatter Plot
```

---

# 📏 Model Evaluation

The project evaluates prediction accuracy using:

### Mean Absolute Error (MAE)

Mean Absolute Error measures the average absolute difference between predicted and actual exam scores.

A lower MAE indicates better prediction accuracy.

---

# 🎯 Learning Outcomes

This project demonstrates:

- Data preprocessing with Pandas
- Feature selection
- Train-test split
- Supervised Machine Learning
- Linear Regression
- Model evaluation using MAE
- Prediction of continuous values
- Data visualization with Matplotlib

---

# 🚀 Future Enhancements

Potential improvements include:

- Use larger real-world datasets
- Add more features (age, assignments, extracurricular activities, etc.)
- Compare multiple regression algorithms
- Hyperparameter tuning
- Save trained model using Pickle
- Build a GUI using Tkinter
- Deploy as a web application using Flask or Streamlit
- Add interactive user input

---

# 📸 Screenshots

Store screenshots inside the `screenshots` folder.

Example:

```
screenshots/
    dataset.png
    prediction_graph.png
```

---

# 📋 Requirements

- Python 3.8 or above
- Pandas
- Scikit-learn
- Matplotlib

Install dependencies:

```bash
pip install pandas scikit-learn matplotlib
```

---

# 👨‍💻 Author

**Maneesh Chintakayala**

Python Developer | Machine Learning Enthusiast | Data Science Enthusiast

---

# 📄 License

This project is developed for educational and learning purposes. You are free to use, modify, and distribute it for personal or academic use.

---

# ⭐ Support

If you found this project useful:

- ⭐ Star this repository
- 🍴 Fork the repository
- 💡 Contribute improvements
- 🐞 Report issues through GitHub Issues

---

# 📌 Project Status

✅ Completed