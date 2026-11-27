from unittest.mock import Mock

import requests
from fastapi.testclient import TestClient

from SOA_Employee_Management.department_service.main import app as soa_department
from SOA_Employee_Management.employee_service import main as soa_employee
from SOA_Employee_Management.payroll_service.main import app as soa_payroll
from microservices.api_gateway import main as gateway
from microservices.payroll_service import main as payroll


def test_soa_department_and_payroll():
    assert TestClient(soa_department).get("/departments/101").json()["name"] == "IT"
    assert TestClient(soa_department).get("/departments/999").status_code == 404
    result = TestClient(soa_payroll).post("/payroll/calculate", json={"employee_id": 1, "basic_salary": 50000})
    assert result.json()["net_salary"] == 58500
    assert TestClient(soa_payroll).post("/payroll/calculate", json={"employee_id": 1, "basic_salary": 0}).status_code == 422


def test_soa_registration_and_notification_failure(monkeypatch):
    soa_employee.employees.clear()
    department = Mock(status_code=200)
    department.json.return_value = {"id": 101, "name": "IT"}
    monkeypatch.setattr(soa_employee.requests, "get", Mock(return_value=department))
    monkeypatch.setattr(soa_employee.requests, "post", Mock(side_effect=requests.ConnectionError()))
    client = TestClient(soa_employee.app)
    result = client.post("/employees", json={"name": "Irfan", "email": "irfan@example.com", "department_id": 101, "salary": 50000})
    assert result.status_code == 200
    assert result.json()["employee"]["department_name"] == "IT"
    assert result.json()["notification"]["status"] == "FAILED"
    assert len(client.get("/employees").json()) == 1
    soa_employee.employees.clear()


def test_soa_missing_department(monkeypatch):
    monkeypatch.setattr(soa_employee.requests, "get", Mock(return_value=Mock(status_code=404)))
    response = TestClient(soa_employee.app).post("/employees", json={
        "name": "Irfan", "email": "irfan@example.com", "department_id": 999, "salary": 50000})
    assert response.status_code == 404


def test_gateway_forwards_status_and_correct_port(monkeypatch):
    upstream = Mock(status_code=404)
    upstream.json.return_value = {"detail": "Employee not found"}
    get = Mock(return_value=upstream)
    monkeypatch.setattr(gateway.requests, "get", get)
    response = TestClient(gateway.app).get("/employees/999")
    assert response.status_code == 404
    get.assert_called_once_with("http://127.0.0.1:8001/employees/999", timeout=5)


def test_payroll_employee_and_upstream_failure(monkeypatch):
    upstream = Mock(status_code=200)
    upstream.json.return_value = {"id": 101, "name": "Irfan", "salary": 50000}
    monkeypatch.setattr(payroll.requests, "get", Mock(return_value=upstream))
    client = TestClient(payroll.app)
    assert client.get("/payroll/101").json()["net_salary"] == 45000
    monkeypatch.setattr(payroll.requests, "get", Mock(side_effect=requests.ConnectionError()))
    assert client.get("/payroll/101").status_code == 502