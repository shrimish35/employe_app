from abc import ABC, abstractmethod


class EmployeeRepository(ABC):
    @abstractmethod
    def get_employees(self):
        pass


class SQLiteRepository(EmployeeRepository):
    def get_employees(self):
        return [{"id": 101, "name": "Rahul", "db": "SQLite"}, {"id": 102, "name": "Amit", "db": "SQLite"}]


class MySQLRepository(EmployeeRepository):
    def get_employees(self):
        return [{"id": 201, "name": "John", "db": "MySQL"}, {"id": 202, "name": "David", "db": "MySQL"}]


class MongoDBRepository(EmployeeRepository):
    def get_employees(self):
        return [{"id": 301, "name": "Neha", "db": "MongoDB"}, {"id": 302, "name": "Priya", "db": "MongoDB"}]


class RepositoryFactory:
    @staticmethod
    def create_repository(db_type: str):
        repositories = {"sqlite": SQLiteRepository, "mysql": MySQLRepository, "mongodb": MongoDBRepository}
        if db_type not in repositories:
            raise ValueError("Unsupported database")
        return repositories[db_type]()


class EmployeeService:
    def __init__(self, repository: EmployeeRepository):
        self.repository = repository

    def get_employees(self):
        return self.repository.get_employees()


if __name__ == "__main__":
    db_type = input("Enter database type: ")
    print(EmployeeService(RepositoryFactory.create_repository(db_type)).get_employees())