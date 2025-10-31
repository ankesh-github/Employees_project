from abc import ABC, abstractmethod
from typing import List, Optional
from models.model import Employee

class EmployeeRepository(ABC):

    @abstractmethod
    def add_employee(self, employee: Employee) -> None:
        pass

    @abstractmethod
    def get_all(self) -> List[Employee]:
        pass

    @abstractmethod
    def get_by_id(self, employee_id: int) -> Optional[Employee]:
        pass

    @abstractmethod
    def update_employee(self, employee_id: int, new_employee: Employee) -> bool:
        pass

    @abstractmethod
    def delete_employee(self, employee_id: int) -> bool:
        pass

    @abstractmethod
    def exists(self, employee_id: int) -> bool:
        pass

    @abstractmethod
    def add_relationship(self, manager_id: int, employee_id: int) -> bool:
        pass
