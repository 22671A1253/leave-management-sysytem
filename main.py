from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from datetime import date
from typing import List

import models, schemas, crud
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Leave Management System", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ── Employee Endpoints ────────────────────────────────────────────────────────

@app.post("/employees/", response_model=schemas.EmployeeOut, tags=["Employees"])
def create_employee(emp: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    if crud.get_employee_by_email(db, emp.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_employee(db, emp)

@app.get("/employees/", response_model=List[schemas.EmployeeOut], tags=["Employees"])
def list_employees(db: Session = Depends(get_db)):
    return crud.get_all_employees(db)

@app.get("/employees/{employee_id}", response_model=schemas.EmployeeOut, tags=["Employees"])
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    emp = crud.get_employee(db, employee_id)
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return emp

# ── Leave Request Endpoints ───────────────────────────────────────────────────

@app.post("/leaves/", response_model=schemas.LeaveOut, tags=["Leave Requests"])
def apply_leave(leave: schemas.LeaveCreate, db: Session = Depends(get_db)):
    # Rule: employee must exist
    emp = crud.get_employee(db, leave.employee_id)
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")

    # Rule: no past dates
    if leave.start_date < date.today():
        raise HTTPException(status_code=400, detail="Cannot apply leave for past dates")

    # Rule: end >= start
    if leave.end_date < leave.start_date:
        raise HTTPException(status_code=400, detail="End date must be on or after start date")

    # Rule: no overlapping leaves
    if crud.has_overlapping_leave(db, leave.employee_id, leave.start_date, leave.end_date):
        raise HTTPException(status_code=400, detail="Overlapping leave request already exists")

    return crud.create_leave(db, leave)

@app.get("/leaves/", response_model=List[schemas.LeaveOut], tags=["Leave Requests"])
def list_all_leaves(db: Session = Depends(get_db)):
    return crud.get_all_leaves(db)

@app.get("/leaves/employee/{employee_id}", response_model=List[schemas.LeaveOut], tags=["Leave Requests"])
def list_employee_leaves(employee_id: int, db: Session = Depends(get_db)):
    if not crud.get_employee(db, employee_id):
        raise HTTPException(status_code=404, detail="Employee not found")
    return crud.get_leaves_by_employee(db, employee_id)

@app.get("/leaves/{leave_id}", response_model=schemas.LeaveOut, tags=["Leave Requests"])
def get_leave(leave_id: int, db: Session = Depends(get_db)):
    leave = crud.get_leave(db, leave_id)
    if not leave:
        raise HTTPException(status_code=404, detail="Leave request not found")
    return leave

@app.put("/leaves/{leave_id}", response_model=schemas.LeaveOut, tags=["Leave Requests"])
def update_leave(leave_id: int, data: schemas.LeaveUpdate, db: Session = Depends(get_db)):
    leave = crud.get_leave(db, leave_id)
    if not leave:
        raise HTTPException(status_code=404, detail="Leave request not found")

    # Rule: only pending leaves can be edited
    if leave.status != "Pending":
        raise HTTPException(status_code=400, detail="Only Pending requests can be updated")

    start = data.start_date or leave.start_date
    end   = data.end_date   or leave.end_date

    if start < date.today():
        raise HTTPException(status_code=400, detail="Cannot set past start date")
    if end < start:
        raise HTTPException(status_code=400, detail="End date must be on or after start date")
    if crud.has_overlapping_leave(db, leave.employee_id, start, end, exclude_id=leave_id):
        raise HTTPException(status_code=400, detail="Updated dates overlap with another leave")

    return crud.update_leave(db, leave_id, data)

@app.delete("/leaves/{leave_id}", tags=["Leave Requests"])
def delete_leave(leave_id: int, db: Session = Depends(get_db)):
    leave = crud.get_leave(db, leave_id)
    if not leave:
        raise HTTPException(status_code=404, detail="Leave request not found")

    # Rule: only pending leaves can be deleted
    if leave.status != "Pending":
        raise HTTPException(status_code=400, detail="Only Pending requests can be deleted")

    crud.delete_leave(db, leave_id)
    return {"message": "Leave request deleted successfully"}

# ── Admin / Workflow Endpoints ────────────────────────────────────────────────

@app.patch("/leaves/{leave_id}/approve", response_model=schemas.LeaveOut, tags=["Admin"])
def approve_leave(leave_id: int, db: Session = Depends(get_db)):
    leave = crud.get_leave(db, leave_id)
    if not leave:
        raise HTTPException(status_code=404, detail="Leave request not found")
    if leave.status != "Pending":
        raise HTTPException(status_code=400, detail="Only Pending requests can be approved")
    return crud.update_status(db, leave_id, "Approved")

@app.patch("/leaves/{leave_id}/reject", response_model=schemas.LeaveOut, tags=["Admin"])
def reject_leave(leave_id: int, db: Session = Depends(get_db)):
    leave = crud.get_leave(db, leave_id)
    if not leave:
        raise HTTPException(status_code=404, detail="Leave request not found")
    if leave.status != "Pending":
        raise HTTPException(status_code=400, detail="Only Pending requests can be rejected")
    return crud.update_status(db, leave_id, "Rejected")

@app.get("/stats/", tags=["Stats"])
def get_stats(db: Session = Depends(get_db)):
    return crud.get_stats(db)
