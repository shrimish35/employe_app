from fastapi import FastAPI, HTTPException
import requests

app = FastAPI(title="Payroll Service")
EMPLOYEE_SERVICE_URL = "http://127.0.0.1:8001"


@app.get("/")
def home():
    return {"message": "Payroll Service Running"}


@app.get("/payroll/{employee_id}")
def calculate_payroll(employee_id: int):
    try:
        response = requests.get(f"{EMPLOYEE_SERVICE_URL}/employees/{employee_id}", timeout=5)
        if response.status_code == 404:
            raise HTTPException(status_code=404, detail="Employee not found")
        response.raise_for_status()
        employee = response.json()
    except requests.RequestException as error:
        raise HTTPException(status_code=502, detail="Employee Service unavailable or request failed") from error
    salary = employee["salary"]
    tax = salary * 0.10
    return {"employee_id": employee_id, "employee_name": employee["name"],
            "gross_salary": salary, "tax": tax, "net_salary": salary - tax}