## Project Name: LeaveFlow — Leave Management System
This project is a full-stack web application built using FastAPI, PostgreSQL, and Streamlit.
It allows employees to apply for leave and admins to manage and approve requests efficiently.

## ❗ Problem Statement (1:00 – 3:00)

In many organizations, leave management is still handled manually or through inefficient systems.

Problems:
Manual tracking leads to errors
No proper validation (overlapping leaves, past dates)
Lack of transparency between employee and admin
Time-consuming approval process
Solution:

LeaveFlow automates the entire leave process with proper validation, role-based access, and real-time tracking.

## ⚙️ Project Overview (3:00 – 5:00)
Key Features:
Employee Registration
Apply for Leave
View Personal Leave Requests
Edit/Delete Pending Requests
Admin Dashboard
Approve/Reject Leave Requests
Real-time Statistics
Workflow:
Employee registers
Employee applies for leave
System validates input
Request is marked as "Pending"
Admin reviews request
Admin approves or rejects
Status is updated
## 🧰 Tech Stack (5:00 – 7:00)
Technology	Purpose
FastAPI	Backend API development
Pydantic	Data validation
SQLAlchemy	ORM for database operations
PostgreSQL	Database
Streamlit	Frontend UI
Why these tools?
FastAPI → Fast and modern backend
Pydantic → Strong validation
SQLAlchemy → Easy database handling
PostgreSQL → Reliable and scalable DB
Streamlit → Simple UI for quick development
## 🗄️ Database Design
# Tables:
Employees Table:
id (Primary Key)
name
email (Unique)
department
created_at
# Leave Requests Table:
id (Primary Key)
employee_id (Foreign Key)
leave_type
start_date
end_date
reason
status
created_at
updated_at
# Relationship:
One Employee → Many Leave Requests
# Design Reason:
Separation of employee and leave data
Efficient querying
Maintain data integrity using foreign keys

## 🔗 Backend API Demo
# API Endpoints:
# Employee APIs:
POST /employees/ → Register employee
GET /employees/ → Get all employees
# Leave APIs:
POST /leaves/ → Apply leave
GET /leaves/ → Get all leaves
GET /leaves/employee/{id} → Employee leaves
PUT /leaves/{id} → Update leave
DELETE /leaves/{id} → Delete leave
# Admin APIs:
PATCH /leaves/{id}/approve
PATCH /leaves/{id}/reject
Stats:
GET /stats/
# Demo Actions:
Create employee
Apply leave
Update leave
Delete leave
Approve/Reject leave

## 🧠 Business Logic
# Rules Implemented:
❌ No past-date leave applications
❌ End date must be after start date
❌ No overlapping leave requests
❌ Only "Pending" requests can be edited or deleted
❌ Only "Pending" requests can be approved/rejected
# Status Flow:

Pending → Approved / Rejected

# Validation:
Email must be unique
Leave type must be valid
Reason cannot be empty

## 💻 Frontend Demo 
# Streamlit Features:
Dashboard with statistics
Apply leave form
View leave requests
Edit/Delete pending requests
Admin panel for approval
# Demo Flow:
Register employee
Apply leave
View request
Admin approves/rejects

## 🎯 Conclusion
# What I Learned:
Building REST APIs using FastAPI
Database design and ORM usage
Data validation using Pydantic
Frontend integration with backend
# Challenges Faced:
Handling overlapping leave logic
Managing API integration with frontend
Implementing validations properly
# Future Improvements:
Add authentication (JWT login system)
Add email notifications
Add role-based login system
Deploy project to cloud

## 📂 Project Structure
leave_management/
├── backend/
├── frontend/
└── database/

## 🚀 Setup Instructions
# Backend:
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
# Frontend:
cd frontend
streamlit run app.py
# Database:
psql -U postgres
\i database/schema.sql