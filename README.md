
# Python OOP Examples

A Python project with object-oriented programming examples using classes and inheritance.

---

## employee.py

A Python program with an `Employee` class and an `HourlyEmployee` subclass that calculates payment from hours and wage.

### How It Works

The `Employee` class stores a name and surname, and its `__str__` method returns them as text, so `print(p)` shows the full name. `HourlyEmployee` inherits from `Employee`, calls the parent constructor with `super().__init__()`, and adds hours and wage. Its `payment_calculation()` method returns hours multiplied by wage.

### Features

- Class with `__init__` constructor
- `__str__` returning a string
- Inheritance with `class HourlyEmployee(Employee)`
- Parent constructor call with `super().__init__()`
- Method returning a calculated value

### How to Run

```bash
python employee.py
```

### Expected Output

```

Tom Jones


Katherine Papa
The wage of the employee is 16 euros
```

## Project Structure

```
.
├── employee.py
└── README.md
```
