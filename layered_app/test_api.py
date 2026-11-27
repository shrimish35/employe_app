import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from database.connection import Base, get_db
from main import app


@pytest.fixture
def client():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    app.dependency_overrides[get_db] = lambda: session
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    session.close()
    engine.dispose()


def test_employee_crud_and_validation(client):
    employee = {"name": "Irfan Khan", "email": "irfan@example.com", "department": "IT", "salary": 75000}
    created = client.post("/employees/", json=employee)
    assert created.status_code == 201
    employee_id = created.json()["id"]
    assert client.post("/employees/", json=employee).status_code == 400
    assert len(client.get("/employees/").json()) == 1
    assert client.get(f"/employees/{employee_id}").json()["name"] == employee["name"]
    updated = client.put(f"/employees/{employee_id}", json={"salary": 90000, "department": "AI/ML"})
    assert updated.status_code == 200 and updated.json()["salary"] == 90000
    assert client.put(f"/employees/{employee_id}", json={"salary": 0}).status_code == 400
    assert client.put(f"/employees/{employee_id}", json={"name": None}).status_code == 422
    assert client.delete(f"/employees/{employee_id}").status_code == 200
    assert client.get(f"/employees/{employee_id}").status_code == 404