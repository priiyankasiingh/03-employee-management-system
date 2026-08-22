-- Employee Management System — SQLite Schema
-- Original article used MySQL; this project uses SQLite for zero-config portability.

CREATE TABLE IF NOT EXISTS employees (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    position TEXT NOT NULL,
    department TEXT NOT NULL,
    salary REAL NOT NULL,
    hire_date TEXT NOT NULL
);

-- Sample queries for data analysis

-- Average salary by department
SELECT department,
       COUNT(*) AS headcount,
       ROUND(AVG(salary), 0) AS avg_salary,
       ROUND(SUM(salary), 0) AS total_payroll
FROM employees
GROUP BY department
ORDER BY avg_salary DESC;

-- Top earners
SELECT id, name, position, department, salary
FROM employees
ORDER BY salary DESC
LIMIT 5;

-- Employees eligible for promotion (below department average)
SELECT e.id, e.name, e.department, e.salary, dept_avg.avg_salary
FROM employees e
JOIN (
    SELECT department, AVG(salary) AS avg_salary
    FROM employees
    GROUP BY department
) dept_avg ON e.department = dept_avg.department
WHERE e.salary < dept_avg.avg_salary;
