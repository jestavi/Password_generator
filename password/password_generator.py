import tkinter as tk
from tkinter import messagebox
import random
import string

# function to generate password
def generate_password():
    try:
        length = int(password_length_entry.get())
        if length <= 0:
            messagebox.showerror("Error", "Password length must be greater than 0")
            return
        characters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(characters) for _ in range(length))
        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for length")

# function to accept
def accept_password():
    messagebox.showinfo("Accepted", f"Username: {username_entry.get()}\nPassword Saved!")

# function to reset
def reset_fields():
    username_entry.delete(0, tk.END)
    password_length_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)

# --- GUI Setup ---
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x300")
root.configure(bg="lightblue")  # ✅ Changed color from orange to light blue

title_label = tk.Label(root, text=": PASSWORD GENERATOR :", font=("Arial", 14, "bold"), bg="lightblue", fg="darkblue")
title_label.pack(pady=10)

# Username
tk.Label(root, text="Enter User Name:", font=("Arial", 10, "bold"), bg="lightblue", fg="black").pack()
username_entry = tk.Entry(root, width=30)
username_entry.pack(pady=5)

# Password Length
tk.Label(root, text="Enter Password Length:", font=("Arial", 10, "bold"), bg="lightblue", fg="black").pack()
password_length_entry = tk.Entry(root, width=30)
password_length_entry.pack(pady=5)

# Generated Password
tk.Label(root, text="Generated Password:", font=("Arial", 10, "bold"), bg="lightblue", fg="black").pack()
password_entry = tk.Entry(root, width=30)
password_entry.pack(pady=5)

# Buttons
generate_button = tk.Button(root, text="GENERATE PASSWORD", command=generate_password, bg="green", fg="white")
generate_button.pack(pady=5)

accept_button = tk.Button(root, text="ACCEPT", command=accept_password, bg="blue", fg="white")
accept_button.pack(pady=5)

reset_button = tk.Button(root, text="RESET", command=reset_fields, bg="red", fg="white")
reset_button.pack(pady=5)

root.mainloop()
