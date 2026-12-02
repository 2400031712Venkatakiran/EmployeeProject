# Employee Payroll Exercise

A Python command-line project demonstrating employee inheritance and salary calculation.

## Features

- Defines an abstract employee base class.
- Models full-time employees with a base salary and bonus.
- Models part-time employees using hours worked and hourly rate.
- Stores employees in a manager class.
- Calculates individual salaries and total payroll.

## Technologies

- Python 3
- Abstract base classes
- Inheritance and polymorphism

## Project structure

```text
.
├── employee.py
└── README.md
```

## Run

```bash
python employee.py
```

Follow the terminal menu to add employees, display salary information, and calculate the payroll total.

## Current limitations

The data is held in memory. Input validation, currency handling, persistence, and automated tests are not currently included.

## Possible improvements

- Add validation for salary, hours, and bonus values.
- Separate employee models from the command-line interface.
- Add persistent storage and unit tests.
- Clarify whether part-time base salary is intentionally excluded from its salary calculation.

## Learning outcomes

Abstract classes, inheritance, method overriding, polymorphism, and aggregation.