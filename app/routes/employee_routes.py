from fastapi import APIRouter, HTTPException, Query
from psycopg.errors import UniqueViolation

from app.schemas import EmployeeCreate, EmployeeUpdate
from app.services import employee_service

router = APIRouter(prefix="/employees", tags=["Employees"])


@router.post("/", status_code=201)
def create_employee(payload: EmployeeCreate):
    try:
        return employee_service.create_employee(payload)
    except UniqueViolation as exc:
        raise HTTPException(status_code=409, detail="Employee email already exists") from exc


@router.get("/")
def list_employees():
    return employee_service.list_employees()


@router.get("/search")
def search_employees(
    name: str | None = None,
    min_age: int | None = Query(default=None, ge=18),
    max_age: int | None = Query(default=None, ge=18),
    min_salary: float | None = Query(default=None, ge=0),
):
    if min_age is not None and max_age is not None and min_age > max_age:
        raise HTTPException(status_code=422, detail="min_age cannot exceed max_age")
    return employee_service.search_employees(name, min_age, max_age, min_salary)


@router.get("/statistics")
def statistics():
    return employee_service.employee_statistics()


@router.get("/{employee_id}")
def get_employee(employee_id: int):
    employee = employee_service.get_employee(employee_id)
    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee


@router.put("/{employee_id}")
def update_employee(employee_id: int, payload: EmployeeUpdate):
    employee = employee_service.update_employee(employee_id, payload)
    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee


@router.delete("/{employee_id}")
def delete_employee(employee_id: int):
    deleted = employee_service.delete_employee(employee_id)
    if deleted is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"message": "Employee deleted", "id": deleted[0]}
