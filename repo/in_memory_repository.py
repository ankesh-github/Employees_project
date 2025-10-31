from typing import List, Optional
from models.model import Employee
from repo.employeeRepository import EmployeeRepository

class InMemoryEmployeeRepository(EmployeeRepository):
    def __init__(self):
        self.employees = {}

    def add_employee(self, employee: Employee) -> None:
        self.employees[employee.id] = employee

    def get_all(self) -> List[Employee]:
        return list(self.employees.values())

    def get_by_id(self, employee_id: int) -> Optional[Employee]:
        return self.employees.get(employee_id)

    def update_employee(self, employee_id: int, new_employee: Employee) -> bool:
        if employee_id in self.employees:
            self.employees[employee_id] = new_employee
            return True
        return False

    def delete_employee(self, employee_id: int) -> bool:
        return self.employees.pop(employee_id, None) is not None

    def exists(self, employee_id: int) -> bool:
        return employee_id in self.employees

    def add_relationship(self, manager_id: int, employee_id: int) -> bool:
        # Just a placeholder for in-memory example
        return manager_id in self.employees and employee_id in self.employees
