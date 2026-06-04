import sqlite3

class EmployeeModel:
    def __init__(self, db_name="employees.db"):
        self.db_name = db_name
        self.init_db()

    def init_db(self):
        """Initialize the database. Handles exceptions if DB is locked or inaccessible."""
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                cursor.execute('''CREATE TABLE IF NOT EXISTS employees (
                                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                                    name TEXT NOT NULL,
                                    position TEXT NOT NULL,
                                    salary REAL NOT NULL
                                  )''')
                conn.commit()
        except sqlite3.Error as e:
            # Exception Handling: Log or raise custom error instead of crashing
            raise Exception(f"Database initialization error: {e}")

    def add_employee(self, name: str, position: str, salary: float):
        """Adds a new employee to the database with validation."""
        if not name or not position:
            raise ValueError("Name and Position cannot be empty.")
        if salary < 0:
            raise ValueError("Salary cannot be negative.")
            
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                cursor.execute("INSERT INTO employees (name, position, salary) VALUES (?, ?, ?)", 
                               (name, position, salary))
                conn.commit()
                return cursor.lastrowid
        except sqlite3.Error as e:
            # Exception Handling: Database insert error
            raise Exception(f"Failed to add employee: {e}")

    def get_all_employees(self):
        """Retrieves all employees."""
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM employees")
                return cursor.fetchall()
        except sqlite3.Error as e:
            raise Exception(f"Failed to retrieve employees: {e}")

    def delete_employee(self, emp_id: int):
        """Deletes an employee by ID."""
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM employees WHERE id = ?", (emp_id,))
                conn.commit()
        except sqlite3.Error as e:
            raise Exception(f"Failed to delete employee: {e}")
