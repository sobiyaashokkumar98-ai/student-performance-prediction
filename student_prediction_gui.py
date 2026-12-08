import tkinter as tk
from tkinter import messagebox
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Load Dataset
data = pd.read_csv("student_data.csv")

X = data[["Attendance", "Study_Hours", "Internal_Marks", "Assignment_Score"]]
y = data["Performance"]

model = DecisionTreeClassifier()
model.fit(X, y)

# Prediction Function
def predict():
    try:
        attendance = int(entry1.get())
        study = int(entry2.get())
        internal = int(entry3.get())
        assignment = int(entry4.get())

        result = model.predict([[attendance, study, internal, assignment]])

        messagebox.showinfo(
            "Prediction Result",
            f"Predicted Performance : {result[0]}"
        )

    except:
        messagebox.showerror("Error", "Please enter valid values!")

# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Student Performance Prediction System")
root.geometry("700x500")
root.configure(bg="#E3F2FD")

heading = tk.Label(
    root,
    text="STUDENT PERFORMANCE PREDICTION SYSTEM",
    font=("Arial",18,"bold"),
    bg="#E3F2FD",
    fg="navy"
)
heading.pack(pady=20)

frame = tk.Frame(root,bg="white",bd=3,relief="ridge")
frame.pack(pady=20)

tk.Label(frame,text="Attendance",font=("Arial",12,"bold"),bg="white").grid(row=0,column=0,padx=20,pady=10)
entry1=tk.Entry(frame,font=("Arial",12),width=20)
entry1.grid(row=0,column=1,pady=10)

tk.Label(frame,text="Study Hours",font=("Arial",12,"bold"),bg="white").grid(row=1,column=0,padx=20,pady=10)
entry2=tk.Entry(frame,font=("Arial",12),width=20)
entry2.grid(row=1,column=1,pady=10)

tk.Label(frame,text="Internal Marks",font=("Arial",12,"bold"),bg="white").grid(row=2,column=0,padx=20,pady=10)
entry3=tk.Entry(frame,font=("Arial",12),width=20)
entry3.grid(row=2,column=1,pady=10)

tk.Label(frame,text="Assignment Marks",font=("Arial",12,"bold"),bg="white").grid(row=3,column=0,padx=20,pady=10)
entry4=tk.Entry(frame,font=("Arial",12),width=20)
entry4.grid(row=3,column=1,pady=10)

btn=tk.Button(
    root,
    text="PREDICT",
    font=("Arial",13,"bold"),
    bg="#28A745",
    fg="white",
    width=15,
    command=predict
)
btn.pack(pady=20)

footer=tk.Label(
    root,
    text="Machine Learning Mini Project",
    font=("Arial",10),
    bg="#E3F2FD",
    fg="gray"
)
footer.pack(side="bottom",pady=10)

root.mainloop()
