import tkinter as tk
from tkinter import messagebox
import random
import string


def generate_password():
    try:
        length = int(length_entry.get())

        if length < 4:
            messagebox.showerror(
                "Invalid Length",
                "Password length must be at least 4."
            )
            return

        characters = (
            string.ascii_letters +
            string.digits +
            string.punctuation
        )

        password = ''.join(random.choice(characters) for _ in range(length))

        password_entry.config(state="normal")
        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)
        password_entry.config(state="readonly")

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid number."
        )


def copy_password():
    password = password_entry.get()

    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")


# Window
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("400x250")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Random Password Generator",
    font=("Arial", 16, "bold")
)
title.pack(pady=10)

tk.Label(root, text="Password Length").pack()

length_entry = tk.Entry(root)
length_entry.pack()

tk.Button(
    root,
    text="Generate Password",
    command=generate_password
).pack(pady=10)

password_entry = tk.Entry(root, width=35, state="readonly")
password_entry.pack()

tk.Button(
    root,
    text="Copy Password",
    command=copy_password
).pack(pady=10)

root.mainloop()