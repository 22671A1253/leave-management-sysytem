-- ============================================================
--  Leave Management System — PostgreSQL Schema
-- ============================================================

CREATE DATABASE leave_db;
\c leave_db;

-- ── Employees ─────────────────────────────────────────────────────────────────
CREATE TABLE employees (
    id          SERIAL PRIMARY KEY,
    name        VARCHAR(100)  NOT NULL,
    email       VARCHAR(150)  NOT NULL UNIQUE,
    department  VARCHAR(100)  NOT NULL,
    created_at  TIMESTAMPTZ   NOT NULL DEFAULT NOW()
);

-- ── Leave Types (reference) ───────────────────────────────────────────────────
CREATE TYPE leave_status AS ENUM ('Pending', 'Approved', 'Rejected');

-- ── Leave Requests ────────────────────────────────────────────────────────────
CREATE TABLE leave_requests (
    id          SERIAL PRIMARY KEY,
    employee_id INT           NOT NULL REFERENCES employees(id) ON DELETE CASCADE,
    leave_type  VARCHAR(50)   NOT NULL
                              CHECK (leave_type IN ('Sick','Casual','Annual','Maternity','Paternity','Unpaid')),
    start_date  DATE          NOT NULL,
    end_date    DATE          NOT NULL,
    reason      VARCHAR(500)  NOT NULL,
    status      VARCHAR(20)   NOT NULL DEFAULT 'Pending'
                              CHECK (status IN ('Pending','Approved','Rejected')),
    created_at  TIMESTAMPTZ   NOT NULL DEFAULT NOW(),
    updated_at  TIMESTAMPTZ,

    CONSTRAINT end_after_start CHECK (end_date >= start_date)
);

-- ── Indexes ───────────────────────────────────────────────────────────────────
CREATE INDEX idx_leave_employee  ON leave_requests(employee_id);
CREATE INDEX idx_leave_status    ON leave_requests(status);
CREATE INDEX idx_leave_dates     ON leave_requests(start_date, end_date);

-- ── Auto-update updated_at ────────────────────────────────────────────────────
CREATE OR REPLACE FUNCTION set_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_leave_updated_at
BEFORE UPDATE ON leave_requests
FOR EACH ROW EXECUTE FUNCTION set_updated_at();

-- ── Seed Data ─────────────────────────────────────────────────────────────────
INSERT INTO employees (name, email, department) VALUES
    ('Arjun Sharma',   'arjun@company.com',   'Engineering'),
    ('Priya Mehta',    'priya@company.com',    'Design'),
    ('Rahul Verma',    'rahul@company.com',    'Marketing'),
    ('Sneha Iyer',     'sneha@company.com',    'HR'),
    ('Vikram Nair',    'vikram@company.com',   'Finance');
