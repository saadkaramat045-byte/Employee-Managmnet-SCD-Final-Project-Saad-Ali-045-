import customtkinter as ctk
from tkinter import messagebox

class EmployeeView(ctk.CTk):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        
        # Color and Aesthetics settings (Addressing "GUI colored desktop app" requirement)
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")
        
        self.title("Employee Management Record")
        self.geometry("600x500")
        
        # Configure grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(5, weight=1)

        # Title Label
        self.title_label = ctk.CTkLabel(self, text="Employee Management Record", font=ctk.CTkFont(size=20, weight="bold"))
        self.title_label.grid(row=0, column=0, columnspan=2, padx=20, pady=(20, 10))

        # Inputs
        self.name_label = ctk.CTkLabel(self, text="Name:")
        self.name_label.grid(row=1, column=0, padx=20, pady=5, sticky="e")
        self.name_entry = ctk.CTkEntry(self, placeholder_text="e.g. John Doe")
        self.name_entry.grid(row=1, column=1, padx=20, pady=5, sticky="w")

        self.position_label = ctk.CTkLabel(self, text="Position:")
        self.position_label.grid(row=2, column=0, padx=20, pady=5, sticky="e")
        self.position_entry = ctk.CTkEntry(self, placeholder_text="e.g. Software Engineer")
        self.position_entry.grid(row=2, column=1, padx=20, pady=5, sticky="w")

        self.salary_label = ctk.CTkLabel(self, text="Salary:")
        self.salary_label.grid(row=3, column=0, padx=20, pady=5, sticky="e")
        self.salary_entry = ctk.CTkEntry(self, placeholder_text="e.g. 75000")
        self.salary_entry.grid(row=3, column=1, padx=20, pady=5, sticky="w")

        # Buttons
        self.add_button = ctk.CTkButton(self, text="Add Employee", command=self.add_employee, fg_color="#2FA572", hover_color="#106A43")
        self.add_button.grid(row=4, column=0, padx=20, pady=20, sticky="e")
        
        self.refresh_button = ctk.CTkButton(self, text="Refresh List", command=self.load_employees)
        self.refresh_button.grid(row=4, column=1, padx=20, pady=20, sticky="w")

        # Text Box for Displaying Records
        self.display_box = ctk.CTkTextbox(self, width=500, height=200)
        self.display_box.grid(row=5, column=0, columnspan=2, padx=20, pady=10, sticky="nsew")

    def add_employee(self):
        """Called when Add Employee button is clicked."""
        name = self.name_entry.get()
        position = self.position_entry.get()
        salary = self.salary_entry.get()
        self.controller.add_employee(name, position, salary)

    def clear_inputs(self):
        """Clears the input fields."""
        self.name_entry.delete(0, 'end')
        self.position_entry.delete(0, 'end')
        self.salary_entry.delete(0, 'end')

    def show_error(self, message):
        """Displays error messages to the user gracefully."""
        messagebox.showerror("Error", message)

    def show_success(self, message):
        """Displays success messages."""
        messagebox.showinfo("Success", message)

    def load_employees(self):
        """Requests employee list from controller to display."""
        self.controller.load_employees()

    def display_employees(self, employees):
        """Displays formatted employee data in the textbox."""
        self.display_box.delete("1.0", "end")
        if not employees:
            self.display_box.insert("end", "No employees found.")
            return
            
        header = f"{'ID':<5} | {'Name':<20} | {'Position':<20} | {'Salary':<10}\n"
        self.display_box.insert("end", header)
        self.display_box.insert("end", "-"*65 + "\n")
        
        for emp in employees:
            row = f"{emp[0]:<5} | {emp[1]:<20} | {emp[2]:<20} | ${emp[3]:<10.2f}\n"
            self.display_box.insert("end", row)
