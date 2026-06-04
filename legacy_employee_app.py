# legacy_employee_app.py
# This is a demonstration of LEGACY code.
# Problems:
# 1. No separation of concerns (GUI and Database logic are in the same file/class).
# 2. Hardcoded values.
# 3. Poor exception handling (application crashes if DB fails or input is wrong).
# 4. Difficult to unit test.

import tkinter as tk
from tkinter import messagebox
import sqlite3

class LegacyEmployeeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Legacy Employee App")
        
        # UI Elements
        tk.Label(root, text="Name:").pack()
        self.name_entry = tk.Entry(root)
        self.name_entry.pack()
        
        tk.Label(root, text="Position:").pack()
        self.position_entry = tk.Entry(root)
        self.position_entry.pack()
        
        tk.Label(root, text="Salary:").pack()
        self.salary_entry = tk.Entry(root)
        self.salary_entry.pack()
        
        tk.Button(root, text="Add Employee", command=self.add_employee).pack()
        
        # DB Initialization (No exception handling here!)
        self.conn = sqlite3.connect('legacy_employees.db')
        self.cursor = self.conn.cursor()
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS employees (
                                id INTEGER PRIMARY KEY, name TEXT, position TEXT, salary REAL)''')
        self.conn.commit()

    def add_employee(self):
        name = self.name_entry.get()
        position = self.position_entry.get()
        salary = self.salary_entry.get() # What if this is not a number? Crash!
        
        # Direct DB call from UI
        self.cursor.execute("INSERT INTO employees (name, position, salary) VALUES (?, ?, ?)", 
                            (name, position, float(salary)))
        self.conn.commit()
        messagebox.showinfo("Success", "Employee added!")
        
if __name__ == "__main__":
    root = tk.Tk()
    app = LegacyEmployeeApp(root)
    root.mainloop()
