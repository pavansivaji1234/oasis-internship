import tkinter as tk
from tkinter import messagebox
import random
import string
import pyperclip  # install via: pip install pyperclip

def generate_password():
    length = password_length.get()
    if length <= 0:
        messagebox.showerror("Error", "Password length must be greater than 0")
        return

    characters = ''
    if var_upper.get():
        characters += string.ascii_uppercase
    if var_lower.get():
        characters += string.ascii_lowercase
    if var_digits.get():
        characters += string.digits
    if var_symbols.get():
        characters += string.punctuation

    if not characters:
        messagebox.showerror("Error", "Please select at least one character set")
        return

    password = ''.join(random.choice(characters) for _ in range(length))
    entry_password.delete(0, tk.END)
    entry_password.insert(0, password)

def copy_password():
    password = entry_password.get()
    if password:
        pyperclip.copy(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")

# GUI setup
window = tk.Tk()
window.title("Password Generator")
window.geometry("350x350")
window.configure(bg="lightblue")

title = tk.Label(window, text="Password Generator", font=("Helvetica", 16, "bold"), bg="lightblue")
title.pack(pady=10)

# Password length
tk.Label(window, text="Password Length:", bg="lightblue").pack()
password_length = tk.IntVar(value=8)
tk.Entry(window, textvariable=password_length).pack(pady=5)

# Options
var_upper = tk.BooleanVar(value=True)
var_lower = tk.BooleanVar(value=True)
var_digits = tk.BooleanVar(value=True)
var_symbols = tk.BooleanVar(value=False)

tk.Checkbutton(window, text="Include Uppercase Letters", variable=var_upper, bg="lightblue").pack()
tk.Checkbutton(window, text="Include Lowercase Letters", variable=var_lower, bg="lightblue").pack()
tk.Checkbutton(window, text="Include Numbers", variable=var_digits, bg="lightblue").pack()
tk.Checkbutton(window, text="Include Symbols", variable=var_symbols, bg="lightblue").pack()

# Generate button
tk.Button(window, text="Generate Password", command=generate_password, bg="navy", fg="white").pack(pady=10)

# Entry to show password
entry_password = tk.Entry(window, font=("Helvetica", 12), justify="center")
entry_password.pack(pady=5)

# Copy button
tk.Button(window, text="Copy to Clipboard", command=copy_password, bg="green", fg="white").pack(pady=5)

# Run the app
window.mainloop()