from fastapi import FastAPI
from singleton_demo import DatabaseConnection

app = FastAPI(title="Singleton Pattern Demo")


@app.get("/employees")
def get_employees():
    db = DatabaseConnection()
    return {"service": "Employee Service", "connection": db.connect(), "object_id": id(db)}


@app.get("/departments")
def get_departments():
    db = DatabaseConnection()
    return {"service": "Department Service", "connection": db.connect(), "object_id": id(db)}