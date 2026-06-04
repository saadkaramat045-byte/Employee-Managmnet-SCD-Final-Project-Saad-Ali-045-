import pytest
import sqlite3
import os
from mvc.model import EmployeeModel

import tempfile

@pytest.fixture
def temp_db():
    """Fixture to create a temporary database for testing."""
    fd, path = tempfile.mkstemp(suffix=".db")
    os.close(fd)
    model = EmployeeModel(path)
    yield model
    if os.path.exists(path):
        try:
            os.remove(path)
        except OSError:
            pass

def test_add_employee_success(temp_db):
    """Test successful employee addition."""
    emp_id = temp_db.add_employee("Alice", "Manager", 90000)
    assert emp_id is not None
    
    employees = temp_db.get_all_employees()
    assert len(employees) == 1
    assert employees[0][1] == "Alice"
    assert employees[0][2] == "Manager"
    assert employees[0][3] == 90000.0

def test_add_employee_validation_failure(temp_db):
    """Test exception handling during validation."""
    with pytest.raises(ValueError, match="Name and Position cannot be empty."):
        temp_db.add_employee("", "Manager", 90000)
        
    with pytest.raises(ValueError, match="Salary cannot be negative."):
        temp_db.add_employee("Bob", "Intern", -500)

def test_get_all_employees_empty(temp_db):
    """Test fetching from an empty DB."""
    employees = temp_db.get_all_employees()
    assert employees == []
