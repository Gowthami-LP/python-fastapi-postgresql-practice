from pydantic import BaseModel, ConfigDict, EmailStr, Field


class EmployeeCreate(BaseModel):
    employee_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    age: int = Field(ge=18)
    salary: float = Field(ge=0)
    department_id: int | None = None


class EmployeeUpdate(BaseModel):
    employee_name: str | None = Field(default=None, min_length=2, max_length=100)
    age: int | None = Field(default=None, ge=18)
    salary: float | None = Field(default=None, ge=0)
    department_id: int | None = None


class EmployeeOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    employee_name: str
    email: str
    age: int
    salary: float
    department_id: int | None = None
