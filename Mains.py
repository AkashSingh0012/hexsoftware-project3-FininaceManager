import tkinter as tk
from tkinter import messagebox

def add_income():
    global balance
    income = float(income_entry.get())  
    balance += income  
    update_labels()  

def add_expense():
    global balance  
    expense = float(expense_entry.get())  
    if expense <= balance:
        balance -= expense  
        update_labels()  
    else:
        messagebox.showerror("Insufficient Balance", "Expenses cannot exceed balance.")

def update_labels():
    balance_label.config(text="Balance: ₹{:.2f}".format(balance))


root = tk.Tk()
root.title("Personal Finance Manager")
root.geometry("300x500")

balance = 0


balance_label = tk.Label(root, text="Balance: ₹0.00")
balance_label.pack()

income_label = tk.Label(root, text="Add Income")
income_label.pack()
income_entry = tk.Entry(root)
income_entry.pack()
income_button = tk.Button(root, text="Add", command=add_income)
income_button.pack()

expense_label = tk.Label(root, text="Add Expense")
expense_label.pack()
expense_entry = tk.Entry(root)
expense_entry.pack()
expense_button = tk.Button(root, text="Add", command=add_expense)
expense_button.pack()


root.mainloop()
