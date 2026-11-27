# Employee architecture exercises

These are separate teaching projects, not one integrated production application. They demonstrate a layered monolith, SOA, microservices, MVC, OOP, SOLID, design patterns and trace-ID logging.

## Setup

From the workspace root on Linux or macOS:

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows, use `python -m venv .venv` and activate with `.venv\Scripts\Activate.ps1`. The individual project requirements files contain the runtime dependencies for those projects.

## Layered employee API

```sh
cd layered_app
uvicorn main:app --reload --port 8000
```

Open http://127.0.0.1:8000/docs. Create, list, retrieve, update and delete employees under `/employees/`. SQLite creates `employees.db` in the current directory. Updates accept partial fields; salary must be positive and email addresses unique.

## SOA example

From `SOA_Employee_Management`, run each command in its own activated terminal:

```sh
uvicorn department_service.main:app --reload --port 8002
uvicorn notification_service.main:app --reload --port 8004
uvicorn payroll_service.main:app --reload --port 8003
uvicorn employee_service.main:app --reload --port 8001
```

Open http://127.0.0.1:8001/docs to register an employee with department `101`, or http://127.0.0.1:8003/docs to calculate payroll. Department and notification APIs are on ports 8002 and 8004. Registration calls both services; notification is simulated, and registration remains successful when notification fails. Employee data is in memory and disappears on restart.

## Microservices example

Stop the SOA services first: these examples reuse ports. From `microservices`, run each command in its own activated terminal:

```sh
uvicorn employee_service.main:app --reload --port 8001
uvicorn department_service.main:app --reload --port 8002
uvicorn payroll_service.main:app --reload --port 8003
uvicorn api_gateway.main:app --reload --port 8000
```

Use the gateway at http://127.0.0.1:8000/docs for `/employees/101`, `/departments/10` and `/payroll/101`. The employee service also supports `POST /employees` directly. Data is in memory, and services are intended to run with one worker each.

## MVC and patterns

Run the MVC example from `mvc_employee_app` with `uvicorn main:app --reload --port 8000`, then open http://127.0.0.1:8000/employees. The controller returns HTML for the collection and JSON for an individual employee.

From `patterns`, run `python factory_demo.py`, `python singleton_demo.py` or `python without_singleton.py`. The corresponding API examples run with `uvicorn factory_api:app --reload` or `uvicorn singleton_api:app --reload`. Factory repositories return sample data only. The singleton is a simplified, non-thread-safe, per-process demonstration, not a production connection pool.

Run `python examples/oop_demo.py` and `python examples/solid_order_demo.py` from the workspace root. The order and database operations are simulations; real payment workflows require transactions, stock reservation, failure handling and idempotency.

## Logging and trace IDs

From `logging_demo`, run `uvicorn main:app --reload --port 8000`. Requests to `/employees/101`, `/employees/105`, `/employees/500` and `/employees/999` demonstrate success, not found, simulated query failure and simulated database unavailability. Every response includes an `X-Trace-ID` header; logs go to `logging_demo/application.log`. These IDs are request-local and are not propagated to other services.

## Tests

From the workspace root:

```sh
python -m pytest -q tests
cd layered_app
python -m pytest -q test_api.py
```

The layered test uses an in-memory database. The service tests mock HTTP calls and do not require servers to be running.

## Notes

These demonstrations have no authentication or authorization and should not be exposed publicly. Monetary calculations use floats for simplicity; production payroll should use decimal arithmetic and defined rounding rules. SQLite and the simulated services do not require MySQL. For a real MySQL installation, follow your distribution's official instructions and use a dedicated least-privilege application account; do not set a predictable root password.

An abstract method can provide a concrete implementation and a subclass can call it with `super()`; abstraction does not prevent that. The simple factory example is not the GoF Factory Method pattern.