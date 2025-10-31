from pydantic import BaseModel
from typing import Optional

# Pydantic model for an Employee
class Employee(BaseModel):
    id: int
    name: str
    position: str
    department: Optional[str] = None
    salary: float
