# FastAPI & Neo4j Employee API

## Overview
A sample API using FastAPI and Neo4j to manage Employees and their relationships.

## Run
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

## Endpoints
- POST /employees/ — Add employee
- GET /employees/ — List employees
- GET /employees/{id} — Get employee by ID
- PUT /employees/{id} — Update employee
- DELETE /employees/{id} — Delete employee
- POST /employees/{manager_id}/manages/{employee_id} — Create MANAGES relationship
