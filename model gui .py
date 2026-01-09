import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import pickle
import pandas as pd




# -----------------------------
# Load model + feature names
# -----------------------------
with open(r"D:\Data Analytics\Projects\rainfall prediction\rainfall_prediction_model.pkl", "rb") as file:
    model_data = pickle.load(file)

model = model_data["model"]
feature_names = model_data["feature_names"]

# -----------------------------
# Prediction function
# -----------------------------
def predict_rainfall():
    try:
        values = [float(entry.get()) for entry in entries]

        input_df = pd.DataFrame([values], columns=feature_names)

        prediction = model.predict(input_df)[0]

        result = "🌧️ Rainfall Expected" if prediction == 1 else "☀️ No Rainfall"
        result_label.config(text=result)

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numeric values!")

# -----------------------------
# GUI Setup
# -----------------------------
root = tk.Tk()
root.title("🌦 Rainfall Prediction System")
root.geometry("500x520")
root.configure(bg="#f0f4f7")
root.resizable(False, False)

# -----------------------------
# Title
# -----------------------------
title = tk.Label(
    root,
    text="Rainfall Prediction",
    font=("Segoe UI", 18, "bold"),
    bg="#f0f4f7",
    fg="#333"
)
title.pack(pady=15)

# -----------------------------
# Main Frame
# -----------------------------
frame = tk.Frame(root, bg="white", bd=2, relief="groove")
frame.pack(padx=20, pady=10, fill="both", expand=True)

labels = [
    "Pressure",
    "Dew Point",
    "Humidity",
    "Cloud",
    "Sunshine",
    "Wind Direction",
    "Wind Speed"
]

entries = []

# -----------------------------
# Input Fields
# -----------------------------
for i, label in enumerate(labels):
    tk.Label(
        frame,
        text=label,
        font=("Segoe UI", 11),
        bg="white",
        anchor="w"
    ).grid(row=i, column=0, padx=15, pady=8, sticky="w")

    entry = ttk.Entry(frame, width=25)
    entry.grid(row=i, column=1, padx=15, pady=8)
    entries.append(entry)

# -----------------------------
# Predict Button
# -----------------------------
predict_btn = tk.Button(
    root,
    text="Predict Rainfall",
    command=predict_rainfall,
    font=("Segoe UI", 12, "bold"),
    bg="#28a745",
    fg="white",
    activebackground="#218838",
    relief="flat",
    padx=20,
    pady=8
)
predict_btn.pack(pady=15)

# -----------------------------
# Result Label
# -----------------------------
result_label = tk.Label(
    root,
    text="",
    font=("Segoe UI", 14, "bold"),
    bg="#f0f4f7",
    fg="#007bff"
)
result_label.pack(pady=10)

root.mainloop()
