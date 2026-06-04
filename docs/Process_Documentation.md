# Software Process Models and Improvement

## 1. Selection of Process Models

For the development of this Employee Management System, we have selected the **Iterative and Incremental Process Model** combined with aspects of **Agile**.

### Justification:
- **Flexibility**: Software requirements for GUIs often change as stakeholders see the visual representations.
- **Incremental Value**: We first develop a functional prototype (the "legacy" version) to establish the basic flow, and then refactor it iteratively into a cleaner MVC architecture.
- **Testing Integration**: This model allows us to implement Unit Testing and Automated Testing iteratively as new components are added.

## 2. Software Process Improvement (SPI)

We demonstrate Software Process Improvement by following a two-phase development lifecycle:

- **Phase 1 (The Baseline)**: We establish a working but flawed codebase (`legacy_employee_app.py`). It lacks separation of concerns, mixes GUI code with database operations, and has poor error handling.
- **Phase 2 (The Refactoring)**: We analyze the baseline (documented in `Code_Review.md`) and apply SPI by refactoring the codebase into an **MVC (Model-View-Controller)** architecture. This drastically improves maintainability, testability, and scalability.

## 3. Implementation of Other SCD Concepts

- **Version Control**: The project uses Git. We commit the legacy code, then make iterative commits for the refactored code and tests, demonstrating a clear history of improvements.
- **Refactoring**: Transforming the monolithic script into structured MVC modules (`model.py`, `view.py`, `controller.py`).
- **Exception Handling**: Adding robust try-except blocks in the Model and Controller to gracefully handle database errors or invalid user inputs without crashing the application.
- **Unit and Automated Testing**: Using `pytest` to automatically test data validations and model interactions.
