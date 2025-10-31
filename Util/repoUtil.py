import os
from repo.in_memory_repository import InMemoryEmployeeRepository
from repo.neo4j_repository import Neo4jEmployeeRepository
from repo.employeeRepository import EmployeeRepository

def get_repository() -> EmployeeRepository:
    db_type = os.getenv("DB_TYPE", "neo4j").lower()

    if db_type == "neo4j":
        uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
        user = os.getenv("NEO4J_USER", "neo4j")
        password = os.getenv("NEO4J_PASSWORD", "admin@123")
        return Neo4jEmployeeRepository(uri, user, password)
    else:
        return InMemoryEmployeeRepository()
