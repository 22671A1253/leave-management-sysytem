from pydantic import BaseModel, EmailStr, field_validator
from datetime import date
from typing import Optional

# ── Employee ──────────────────────────────────────────────────────────────────

class EmployeeCreate(BaseModel):
    name:       str
    email:      EmailStr
    department: str

    @field_validator("name", "department")
    @classmethod
    def not_empty(cls, v):
        if not v.strip():
            raise ValueError("Field cannot be blank")
        return v.strip()

class EmployeeOut(EmployeeCreate):
    id: int
    class Config:
        from_attributes = True

# ── Leave Request ─────────────────────────────────────────────────────────────

LEAVE_TYPES = {"Sick", "Casual", "Annual", "Maternity", "Paternity", "Unpaid"}

class LeaveCreate(BaseModel):
    employee_id: int
    leave_type:  str
    start_date:  date
    end_date:    date
    reason:      str

    @field_validator("leave_type")
    @classmethod
    def valid_type(cls, v):
        if v not in LEAVE_TYPES:
            raise ValueError(f"leave_type must be one of {LEAVE_TYPES}")
        return v

    @field_validator("reason")
    @classmethod
    def not_empty(cls, v):
        if not v.strip():
            raise ValueError("Reason cannot be blank")
        return v.strip()

class LeaveUpdate(BaseModel):
    leave_type: Optional[str]  = None
    start_date: Optional[date] = None
    end_date:   Optional[date] = None
    reason:     Optional[str]  = None

class LeaveOut(BaseModel):
    id:          int
    employee_id: int
    leave_type:  str
    start_date:  date
    end_date:    date
    reason:      str
    status:      str

    class Config:
        from_attributes = True
