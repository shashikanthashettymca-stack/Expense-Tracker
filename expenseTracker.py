import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt

FILE_NAME = "expenses.csv"

# Create CSV if not exists
if not os.path.exists("D:\\Projects\\Expense_Tracker\\expenses.csv"):
    df = pd.DataFrame(columns=["Date", "Category", "Amount"])
    df.to_csv(FILE_NAME, index=False)

def add_expense():
    date = date_entry.get()
    category = category_entry.get()
    amount = amount_entry.get()

    if date == "" or category == "" or amount == "":
        messagebox.showerror("Error", "All fields are required")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Error", "Amount must be numeric")
        return

    df = pd.read_csv(FILE_NAME)
    new_row = pd.DataFrame([[date, category, amount]],
                           columns=["Date", "Category", "Amount"])
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(FILE_NAME, index=False)

    clear_fields()
    load_data()

def clear_fields():
    date_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

def load_data():
    for row in tree.get_children():
        tree.delete(row)

    df = pd.read_csv(FILE_NAME)
    for _, row in df.iterrows():
        tree.insert("", tk.END, values=list(row))

def analyze_expenses():
    df = pd.read_csv(FILE_NAME)

    if df.empty:
        messagebox.showinfo("Info", "No data available")
        return

    total = np.sum(df["Amount"])
    avg = np.mean(df["Amount"])
    max_exp = np.max(df["Amount"])

    summary = f"""
Total Expense: ₹{total}
Average Expense: ₹{avg:.2f}
Highest Expense: ₹{max_exp}
"""
    messagebox.showinfo("Analysis", summary)

def show_category_chart():
    df = pd.read_csv(FILE_NAME)
    if df.empty:
        return

    summary = df.groupby("Category")["Amount"].sum()
    summary.plot(kind="bar", title="Category-wise Expense")
    plt.ylabel("Amount")
    plt.show()

# GUI Setup
root = tk.Tk()
root.title("Expense Tracker & Analyzer")
root.geometry("800x500")

# Input Section
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Date (YYYY-MM-DD)").grid(row=0, column=0)
tk.Label(frame, text="Category").grid(row=0, column=1)
tk.Label(frame, text="Amount").grid(row=0, column=2)

date_entry = tk.Entry(frame)
category_entry = tk.Entry(frame)
amount_entry = tk.Entry(frame)

date_entry.grid(row=1, column=0)
category_entry.grid(row=1, column=1)
amount_entry.grid(row=1, column=2)

tk.Button(frame, text="Add Expense", command=add_expense)\
    .grid(row=1, column=3, padx=10)

# Table
columns = ("Date", "Category", "Amount")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
tree.pack(fill=tk.BOTH, expand=True)

# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Analyze", command=analyze_expenses)\
    .grid(row=0, column=0, padx=10)

tk.Button(btn_frame, text="Category Chart", command=show_category_chart)\
    .grid(row=0, column=1, padx=10)

load_data()
root.mainloop()
