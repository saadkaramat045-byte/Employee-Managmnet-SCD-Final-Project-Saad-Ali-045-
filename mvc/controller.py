class EmployeeController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        # Linking the view to this controller
        self.view.controller = self
        
        # Load employees initially
        self.load_employees()

    def run(self):
        """Starts the application."""
        self.view.mainloop()

    def add_employee(self, name: str, position: str, salary_str: str):
        """Validates input, updates model, and handles exceptions."""
        try:
            # Exception Handling: Data type validation
            if not salary_str:
                raise ValueError("Salary cannot be empty.")
            salary = float(salary_str)
            
            # Delegate to model
            self.model.add_employee(name, position, salary)
            
            # Update UI
            self.view.show_success("Employee added successfully!")
            self.view.clear_inputs()
            self.load_employees()
            
        except ValueError as ve:
            # Exception Handling: Catches float conversion or business logic errors
            self.view.show_error(f"Invalid input: {ve}")
        except Exception as e:
            # Exception Handling: Catches database or other unexpected errors
            self.view.show_error(f"System Error: {e}")

    def load_employees(self):
        """Fetches employees from model and sends them to view."""
        try:
            employees = self.model.get_all_employees()
            self.view.display_employees(employees)
        except Exception as e:
            self.view.show_error(f"Failed to load records: {e}")
