import tkinter as tk
from tkinter import messagebox


def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            raise ValueError

        bmi = weight / (height ** 2)

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        result_label.config(
            text=f"BMI: {bmi:.2f}\nCategory: {category}"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid positive numbers."
        )


# Window
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("350x300")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="BMI Calculator",
    font=("Arial", 16, "bold")
)
title.pack(pady=10)

# Weight
tk.Label(root, text="Weight (kg)").pack()

weight_entry = tk.Entry(root)
weight_entry.pack()

# Height
tk.Label(root, text="Height (m)").pack(pady=(10, 0))

height_entry = tk.Entry(root)
height_entry.pack()

# Button
calculate_button = tk.Button(
    root,
    text="Calculate BMI",
    command=calculate_bmi
)
calculate_button.pack(pady=20)

# Result
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 12)
)
result_label.pack()

root.mainloop()