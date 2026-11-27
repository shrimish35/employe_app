from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import requests

app = FastAPI(title="Employee API Gateway")
EMPLOYEE_URL = "http://127.0.0.1:8001"
DEPARTMENT_URL = "http://127.0.0.1:8002"
PAYROLL_URL = "http://127.0.0.1:8003"


def forward(url: str):
    try:
        response = requests.get(url, timeout=5)
        return JSONResponse(status_code=response.status_code, content=response.json())
    except (requests.RequestException, ValueError) as error:
        raise HTTPException(status_code=502, detail="Upstream service unavailable or returned invalid JSON") from error


@app.get("/")
def home():
    return {"message": "API Gateway Running"}


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    return forward(f"{EMPLOYEE_URL}/employees/{employee_id}")


@app.get("/departments/{department_id}")
def get_department(department_id: int):
    return forward(f"{DEPARTMENT_URL}/departments/{department_id}")


@app.get("/payroll/{employee_id}")
def get_payroll(employee_id: int):
    return forward(f"{PAYROLL_URL}/payroll/{employee_id}")