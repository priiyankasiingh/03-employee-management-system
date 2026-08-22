# Employee Management System using Python

A **database-driven employee management system** with CRUD operations, salary promotion tracking, and **HR analytics** — built for data analyst portfolio demonstration.

Inspired by attrition challenges where lack of timely recognition leads to employee turnover (35% attrition scenario).

## Project Overview

| Item | Details |
|------|---------|
| **Role** | Data Analyst / Python Developer |
| **Domain** | HR / Workforce Analytics |
| **Database** | SQLite (zero-config; MySQL-compatible SQL) |
| **Tools** | Python, SQL, pandas, matplotlib, seaborn |

### Core Operations

| # | Operation | Description |
|---|-----------|-------------|
| 1 | **Add Employee** | Insert new employee record |
| 2 | **Remove Employee** | Delete employee by ID |
| 3 | **Promote Employee** | Increase salary (recognition/reward) |
| 4 | **Display Employees** | View all records |
| 5 | **HR Analytics** | Salary stats, department breakdown |
| 6 | **Export Reports** | CSV + visualization charts |

### Business Context

> Five high-performing employees quit due to lack of timely recognition. Management needs a system to track employees and use **data-driven insights** to identify and reward top performers before attrition happens.

## Skills Demonstrated

- Python OOP & modular architecture
- SQL CRUD operations (INSERT, SELECT, UPDATE, DELETE)
- Database design & persistent storage
- HR analytics (payroll summary, department headcount)
- Data export & visualization
- CLI application development

## Project Structure

```
03-employee-management-system/
├── README.md
├── requirements.txt
├── data/
│   └── employees.db          # Auto-created SQLite database
├── sql/
│   └── schema.sql            # Table schema + sample analytics queries
├── src/
│   ├── main.py               # CLI menu + demo mode
│   ├── database.py           # DB connection & seed data
│   ├── employee_manager.py   # CRUD operations
│   └── analytics.py          # HR reporting & charts
└── outputs/                  # Exported CSV + charts
```

## Database Schema

| Column | Type | Description |
|--------|------|-------------|
| `id` | TEXT (PK) | Unique employee ID |
| `name` | TEXT | Full name |
| `position` | TEXT | Job title |
| `department` | TEXT | Department (Engineering, HR, etc.) |
| `salary` | REAL | Annual salary in INR |
| `hire_date` | TEXT | Date of joining (YYYY-MM-DD) |

## Setup & Run

### 1. Install dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Interactive mode (full menu)

```bash
cd src
python main.py
```

### 3. Demo mode (non-interactive — great for portfolio reviewers)

```bash
cd src
python main.py --demo
```

### 4. Re-seed sample data

```bash
cd src
python main.py --seed --demo
```

## Sample Employees (Pre-loaded)

| ID | Name | Position | Department | Salary |
|----|------|----------|------------|--------|
| E001 | Rahul Sharma | Software Engineer | Engineering | ₹85,000 |
| E002 | Priya Nair | HR Manager | Human Resources | ₹72,000 |
| E003 | Amit Patel | Accountant | Accounts | ₹55,000 |
| E004 | Sneha Reddy | Maintenance Lead | Maintenance | ₹48,000 |
| E005 | Vikram Singh | Housekeeping Supervisor | Housekeeping | ₹32,000 |
| E006 | Ananya Das | Senior Developer | Engineering | ₹1,05,000 |
| E007 | Karan Mehta | Payroll Analyst | Accounts | ₹58,000 |
| E008 | Meera Iyer | Recruiter | Human Resources | ₹45,000 |

## Sample Outputs (Demo Mode)

```
=== HR Analytics Summary ===
Total employees: 9
Average salary: ₹63,889
Highest paid: Ananya Das (₹1,05,000)

=== Employees by Department ===
                 headcount  avg_salary  total_payroll
Engineering              3     85000.0         255000
Human Resources          2     58500.0         117000
...
```

Exported files in `outputs/`:
- `employees_export.csv` — full employee table
- `department_summary.csv` — aggregated HR metrics
- `hr_analytics_charts.png` — salary & headcount charts

## Upgrades from Original Article

| Original (GeeksforGeeks) | This Repo |
|--------------------------|-----------|
| MySQL (requires server setup) | **SQLite** (runs instantly) |
| 4 basic CRUD operations | CRUD + **HR analytics** + export |
| Interactive only | **Demo mode** for portfolio |
| No reporting | CSV export + **charts** |
| Flat script | Modular OOP architecture |
| 4 columns | Added **department** & **hire_date** |

## SQL Analytics Queries

See `sql/schema.sql` for ready-to-run queries:
- Average salary by department
- Top earners ranking
- Employees below department average (promotion candidates)

## Author

Portfolio project for **Data Analyst** role preparation.

## License

MIT — free to use for learning and portfolio building.
