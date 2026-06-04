# Code Review: Legacy Employee App

## Reviewer Notes
**Review Date**: 2026-06-04
**Target File**: `legacy_employee_app.py`

### Issues Identified (SPI - Software Process Improvement)

1. **Tight Coupling (No MVC)**: The graphical user interface (Tkinter) and the database logic (sqlite3) are completely tangled. If we want to change the database to PostgreSQL, we have to touch the UI code.
2. **Missing Exception Handling**: 
   - `float(salary)` will throw a `ValueError` and crash the application if the user types "ABC" instead of a number.
   - Database connection failures are not caught, which could lead to ungraceful crashes.
3. **Lack of Extensibility**: Hard to add new features like reading all employees or updating an employee without making the file massive.
4. **Poor UI/UX**: The application uses standard basic `tkinter` which lacks modern styling and coloring.
5. **Untestable**: We cannot test the database logic without opening the GUI window, making automated unit testing impossible.

### Action Items for Refactoring

1. **Adopt MVC Architecture**: 
   - Extract data logic to `mvc/model.py`.
   - Extract UI logic to `mvc/view.py`.
   - Use `mvc/controller.py` to handle communication between Model and View.
2. **Implement CustomTkinter**: Use `customtkinter` to make the application colorful and modern.
3. **Add Exception Handling**: Wrap DB calls and type conversions in `try-except` blocks.
4. **Create Automated Tests**: Implement `pytest` to automatically test the `model.py` logic.
