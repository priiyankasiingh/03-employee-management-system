"""Employee CRUD operations backed by SQLite."""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass


@dataclass
class Employee:
    id: str
    name: str
    position: str
    department: str
    salary: float
    hire_date: str


class EmployeeManager:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def check_employee(self, employee_id: str) -> bool:
        row = self.conn.execute(
            "SELECT 1 FROM employees WHERE id = ?", (employee_id,)
        ).fetchone()
        return row is not None

    def add_employee(
        self,
        employee_id: str,
        name: str,
        position: str,
        department: str,
        salary: float,
        hire_date: str,
    ) -> None:
        if self.check_employee(employee_id):
            raise ValueError(f"Employee {employee_id} already exists.")

        self.conn.execute(
            """
            INSERT INTO employees (id, name, position, department, salary, hire_date)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (employee_id, name, position, department, salary, hire_date),
        )
        self.conn.commit()

    def remove_employee(self, employee_id: str) -> None:
        if not self.check_employee(employee_id):
            raise ValueError(f"Employee {employee_id} does not exist.")

        self.conn.execute("DELETE FROM employees WHERE id = ?", (employee_id,))
        self.conn.commit()

    def promote_employee(self, employee_id: str, raise_amount: float) -> float:
        if not self.check_employee(employee_id):
            raise ValueError(f"Employee {employee_id} does not exist.")
        if raise_amount <= 0:
            raise ValueError("Raise amount must be positive.")

        row = self.conn.execute(
            "SELECT salary FROM employees WHERE id = ?", (employee_id,)
        ).fetchone()
        new_salary = float(row["salary"]) + raise_amount

        self.conn.execute(
            "UPDATE employees SET salary = ? WHERE id = ?",
            (new_salary, employee_id),
        )
        self.conn.commit()
        return new_salary

    def get_all_employees(self) -> list[Employee]:
        rows = self.conn.execute(
            "SELECT id, name, position, department, salary, hire_date FROM employees ORDER BY id"
        ).fetchall()
        return [Employee(**dict(row)) for row in rows]

    def get_employee(self, employee_id: str) -> Employee | None:
        row = self.conn.execute(
            "SELECT id, name, position, department, salary, hire_date FROM employees WHERE id = ?",
            (employee_id,),
        ).fetchone()
        return Employee(**dict(row)) if row else None
