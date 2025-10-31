from typing import List, Optional
from neo4j import GraphDatabase
from models.model import Employee
from repo.employeeRepository import EmployeeRepository

class Neo4jEmployeeRepository(EmployeeRepository):

    def __init__(self, uri: str, user: str, password: str):
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def close(self):
        self.driver.close()

    def add_employee(self, employee: Employee) -> None:
        with self.driver.session() as session:
            session.run(
                "CREATE (e:Employee {id: $id, name: $name, position: $position, department: $department, salary: $salary})",
                id=employee.id, name=employee.name, position=employee.position,
                department=employee.department, salary=employee.salary
            )

    def get_all(self) -> List[Employee]:
        with self.driver.session() as session:
            result = session.run("MATCH (e:Employee) RETURN e")
            return [Employee(**dict(record["e"])) for record in result]

    def get_by_id(self, employee_id: int) -> Optional[Employee]:
        with self.driver.session() as session:
            result = session.run("MATCH (e:Employee {id: $id}) RETURN e", id=employee_id)
            record = result.single()
            return Employee(**dict(record["e"])) if record else None

    def update_employee(self, employee_id: int, new_employee: Employee) -> bool:
        with self.driver.session() as session:
            result = session.run(
                "MATCH (e:Employee {id: $id}) "
                "SET e.name = $name, e.position = $position, e.department = $department, e.salary = $salary "
                "RETURN e",
                id=employee_id, name=new_employee.name, position=new_employee.position,
                department=new_employee.department, salary=new_employee.salary
            )
            return result.single() is not None

    def delete_employee(self, employee_id: int) -> bool:
        with self.driver.session() as session:
            session.run("MATCH (e:Employee {id: $id}) DETACH DELETE e", id=employee_id)
            return True

    def exists(self, employee_id: int) -> bool:
        with self.driver.session() as session:
            result = session.run("MATCH (e:Employee {id: $id}) RETURN e", id=employee_id)
            return result.single() is not None

        
    def add_relationship(self, manager_id: int, employee_id: int) -> bool:
        with self.driver.session() as session:
            records = list(session.run("""
                MATCH (m:Employee {id: $manager_id}), (e:Employee {id: $employee_id})
                MERGE (m)-[:MANAGES]->(e)
                RETURN m, e
                """, manager_id=manager_id, employee_id=employee_id))

        # Return True if relationship created or already exists
       # return result.single() is not None
        return len(records) > 0
    


