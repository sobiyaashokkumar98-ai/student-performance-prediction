# Student Performance Prediction System

A machine learning project that predicts a student's performance category
based on academic factors, built with Python and scikit-learn.

## Features
- Trains a Decision Tree Classifier on student data
- 80/20 train-test split to evaluate accuracy
- Tkinter GUI for instant predictions

## Dataset
`student_data.csv` contains:
- Attendance
- Study_Hours
- Internal_Marks
- Assignment_Score
- Performance (target)

## Tech Stack
Python, pandas, scikit-learn, Tkinter

## How to Run
1. Install libraries:
   pip install pandas scikit-learn
2. Run the model:
   python student_prediction.py
3. Run the GUI:
   python student_prediction_gui.py

## Result
Model Accuracy: [X]%

## Future Improvements
- Add confusion matrix and classification report
- Compare with Random Forest
