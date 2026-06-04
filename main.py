from mvc.model import EmployeeModel
from mvc.view import EmployeeView
from mvc.controller import EmployeeController

def main():
    # Initialize MVC components
    model = EmployeeModel()
    view = EmployeeView(controller=None) # Controller injected later
    controller = EmployeeController(model, view)
    
    # Run the application
    controller.run()

if __name__ == "__main__":
    main()
