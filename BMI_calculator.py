import tkinter as tk
from tkinter import messagebox

def calculate_bmi():
    try:
        weight = float(entry_weight.get())
        feet = float(entry_feet.get())

        if weight <= 0 or feet <= 0:
            messagebox.showerror("Error", "Weight and height must be greater than zero.")
            return

        # Convert height in feet to meters
        height_m = feet * 0.3048  # 1 foot = 0.3048 meters

        bmi = weight / (height_m ** 2)
        bmi = round(bmi, 2)

        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 25:
            category = "Normal weight"
        elif 25 <= bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        result_label.config(text=f"BMI: {bmi}\nCategory: {category}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers for weight and height.")

# Set up the window
window = tk.Tk()
window.title("BMI Calculator")
window.geometry("300x300")
window.configure(bg="lightblue")

# Title label
title_label = tk.Label(window, text="BMI Calculator", font=("Helvetica", 16, "bold"), bg="lightblue")
title_label.pack(pady=10)

# Weight input
label_weight = tk.Label(window, text="Enter weight (kg):", bg="lightblue")
label_weight.pack()
entry_weight = tk.Entry(window)
entry_weight.pack(pady=5)

# Height input - Feet only
label_feet = tk.Label(window, text="Enter height (feet):", bg="lightblue")
label_feet.pack()
entry_feet = tk.Entry(window)
entry_feet.pack(pady=5)

# Calculate button
calculate_button = tk.Button(window, text="Calculate BMI", command=calculate_bmi, bg="navy", fg="white")
calculate_button.pack(pady=10)

# Result display
result_label = tk.Label(window, text="", font=("Helvetica", 12), bg="lightblue")
result_label.pack(pady=10)

# Run the GUI
window.mainloop()