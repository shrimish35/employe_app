from logging_config import logger


class EmployeeRepository:
    def get_employee(self, employee_id: int):
        logger.debug("Repository received employee ID: %s", employee_id)
        if employee_id == 500:
            raise RuntimeError("Database query execution failed")
        if employee_id == 999:
            logger.critical("Database infrastructure is unavailable")
            raise ConnectionError("Database service unavailable")
        logger.info("Fetching employee from repository")
        employees = {101: {"id": 101, "name": "Rahul", "salary": 50000}}
        return employees.get(employee_id)