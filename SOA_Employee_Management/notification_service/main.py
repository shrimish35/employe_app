import logging

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI(title="Notification Service")
logger = logging.getLogger("uvicorn.error")


class NotificationRequest(BaseModel):
    employee_name: str
    email: EmailStr
    message: str


@app.get("/")
def home():
    return {"message": "Notification Service is running"}


@app.post("/notifications")
def send_notification(request: NotificationRequest):
    logger.info("Simulated notification to %s (%s): %s", request.employee_name, request.email, request.message)
    return {"status": "SUCCESS", "message": f"Notification sent to {request.email}"}