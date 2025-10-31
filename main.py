from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from Util.repoUtil import get_repository
from models.model import Employee

# Request body model for relationship
class RelationshipRequest(BaseModel):
    manager_id: int
    employee_id: int

app = FastAPI(title="FastAPI & Neo4j Employee API")

repo = get_repository()

@app.post("/employees/", response_model=Employee)
def create_employee(employee: Employee):
    if repo.exists(employee.id):
        raise HTTPException(status_code=400, detail="Employee with this ID already exists.")
    repo.add_employee(employee)
    return employee

@app.get("/employees/", response_model=List[Employee])
def read_employees():
    return repo.get_all()

@app.get("/employees/{employee_id}", response_model=Employee)
def read_employee(employee_id: int):
    emp = repo.get_by_id(employee_id)
    if emp is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return emp

@app.put("/employees/{employee_id}", response_model=Employee)
def update_employee(employee_id: int, updated_employee: Employee):
    success = repo.update_employee(employee_id, updated_employee)
    if not success:
        raise HTTPException(status_code=404, detail="Employee not found")
    return updated_employee

@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):
    success = repo.delete_employee(employee_id)
    if not success:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"detail": "Employee deleted successfully"}


# ✅ Relationship endpoint
@app.post("/employees/relationship")
def create_relationship(req: RelationshipRequest):
    success = repo.add_relationship(req.manager_id, req.employee_id)
    if not success:
        raise HTTPException(status_code=404, detail="Manager or Employee not found")
    return {"detail": f"Manager {req.manager_id} now manages Employee {req.employee_id}"}

