from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from datetime import date
import models, schemas

# ── Employee ──────────────────────────────────────────────────────────────────

def create_employee(db: Session, data: schemas.EmployeeCreate):
    emp = models.Employee(**data.model_dump())
    db.add(emp)
    db.commit()
    db.refresh(emp)
    return emp

def get_employee(db: Session, employee_id: int):
    return db.query(models.Employee).filter(models.Employee.id == employee_id).first()

def get_employee_by_email(db: Session, email: str):
    return db.query(models.Employee).filter(models.Employee.email == email).first()

def get_all_employees(db: Session):
    return db.query(models.Employee).all()

# ── Leave Request ─────────────────────────────────────────────────────────────

def create_leave(db: Session, data: schemas.LeaveCreate):
    leave = models.LeaveRequest(**data.model_dump())
    db.add(leave)
    db.commit()
    db.refresh(leave)
    return leave

def get_leave(db: Session, leave_id: int):
    return db.query(models.LeaveRequest).filter(models.LeaveRequest.id == leave_id).first()

def get_all_leaves(db: Session):
    return db.query(models.LeaveRequest).order_by(models.LeaveRequest.created_at.desc()).all()

def get_leaves_by_employee(db: Session, employee_id: int):
    return (db.query(models.LeaveRequest)
              .filter(models.LeaveRequest.employee_id == employee_id)
              .order_by(models.LeaveRequest.created_at.desc())
              .all())

def has_overlapping_leave(db: Session, employee_id: int,
                          start: date, end: date, exclude_id: int = None):
    q = (db.query(models.LeaveRequest)
           .filter(
               models.LeaveRequest.employee_id == employee_id,
               models.LeaveRequest.status != "Rejected",
               models.LeaveRequest.start_date <= end,
               models.LeaveRequest.end_date   >= start,
           ))
    if exclude_id:
        q = q.filter(models.LeaveRequest.id != exclude_id)
    return q.first() is not None

def update_leave(db: Session, leave_id: int, data: schemas.LeaveUpdate):
    leave = get_leave(db, leave_id)
    update_data = data.model_dump(exclude_unset=True)
    for key, val in update_data.items():
        setattr(leave, key, val)
    db.commit()
    db.refresh(leave)
    return leave

def update_status(db: Session, leave_id: int, status: str):
    leave = get_leave(db, leave_id)
    leave.status = status
    db.commit()
    db.refresh(leave)
    return leave

def delete_leave(db: Session, leave_id: int):
    leave = get_leave(db, leave_id)
    db.delete(leave)
    db.commit()

# ── Stats ─────────────────────────────────────────────────────────────────────

def get_stats(db: Session):
    leaves = db.query(models.LeaveRequest).all()
    return {
        "total":    len(leaves),
        "pending":  sum(1 for l in leaves if l.status == "Pending"),
        "approved": sum(1 for l in leaves if l.status == "Approved"),
        "rejected": sum(1 for l in leaves if l.status == "Rejected"),
    }
