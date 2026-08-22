"""Database setup and connection helpers."""

from __future__ import annotations

import sqlite3
from pathlib import Path

DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent / "data" / "employees.db"

SEED_EMPLOYEES = [
    ("E001", "Rahul Sharma", "Software Engineer", "Engineering", 85000, "2021-03-15"),
    ("E002", "Priya Nair", "HR Manager", "Human Resources", 72000, "2019-07-01"),
    ("E003", "Amit Patel", "Accountant", "Accounts", 55000, "2020-11-20"),
    ("E004", "Sneha Reddy", "Maintenance Lead", "Maintenance", 48000, "2018-05-10"),
    ("E005", "Vikram Singh", "Housekeeping Supervisor", "Housekeeping", 32000, "2022-01-08"),
    ("E006", "Ananya Das", "Senior Developer", "Engineering", 105000, "2017-09-12"),
    ("E007", "Karan Mehta", "Payroll Analyst", "Accounts", 58000, "2021-08-25"),
    ("E008", "Meera Iyer", "Recruiter", "Human Resources", 45000, "2023-02-14"),
]

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS employees (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    position TEXT NOT NULL,
    department TEXT NOT NULL,
    salary REAL NOT NULL,
    hire_date TEXT NOT NULL
);
"""


def get_connection(db_path: Path | None = None) -> sqlite3.Connection:
    """Open SQLite connection and ensure schema exists."""
    path = db_path or DEFAULT_DB_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute(CREATE_TABLE_SQL)
    conn.commit()
    return conn


def seed_database(conn: sqlite3.Connection, force: bool = False) -> int:
    """Insert sample employees if table is empty (or force re-seed)."""
    count = conn.execute("SELECT COUNT(*) FROM employees").fetchone()[0]
    if count > 0 and not force:
        return 0

    if force:
        conn.execute("DELETE FROM employees")

    conn.executemany(
        "INSERT OR REPLACE INTO employees (id, name, position, department, salary, hire_date) VALUES (?, ?, ?, ?, ?, ?)",
        SEED_EMPLOYEES,
    )
    conn.commit()
    return len(SEED_EMPLOYEES)
