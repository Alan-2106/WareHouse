import tkinter as tk
from tkinter import messagebox
from database import change_password

def show_change_pw(empno):
    win = tk.Toplevel()
    win.title("Change Password")

    tk.Label(win, text="Current Password:").grid(row=0, column=0)
    old_entry = tk.Entry(win, show="*")
    old_entry.grid(row=0, column=1)

    tk.Label(win, text="New Password:").grid(row=1, column=0)
    new_entry = tk.Entry(win, show="*")
    new_entry.grid(row=1, column=1)

    def do_change():
        success = change_password(empno, old_entry.get(), new_entry.get())
        if success:
            messagebox.showinfo("Success!!!", "Change Password Success!!!")
            win.destroy()
        else:
            messagebox.showerror("Error!!!", "Current Password Incorrect!!!")

    tk.Button(win, text="Change", command=do_change).grid(row=2, columnspan=2)