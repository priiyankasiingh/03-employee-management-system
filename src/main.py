"""CLI entry point for the Employee Management System."""

from __future__ import annotations

import argparse
from pathlib import Path

from analytics import export_reports, print_analytics_summary
from database import DEFAULT_DB_PATH, get_connection, seed_database
from employee_manager import EmployeeManager


def print_employees(manager: EmployeeManager) -> None:
    employees = manager.get_all_employees()
    if not employees:
        print("\nNo employees found.")
        return

    print(f"\n{'=' * 50}")
    print(f"{'ID':<8} {'Name':<22} {'Position':<22} {'Dept':<18} {'Salary':>10}")
    print(f"{'=' * 50}")
    for emp in employees:
        print(
            f"{emp.id:<8} {emp.name:<22} {emp.position:<22} {emp.department:<18} ₹{emp.salary:>8,.0f}"
        )
    print(f"{'=' * 50}")
    print(f"Total: {len(employees)} employees")


def interactive_menu(manager: EmployeeManager, output_dir: Path) -> None:
    while True:
        print("\n" + "=" * 40)
        print("  Employee Management System")
        print("=" * 40)
        print("1. Add Employee")
        print("2. Remove Employee")
        print("3. Promote Employee (Salary Raise)")
        print("4. Display All Employees")
        print("5. HR Analytics Summary")
        print("6. Export Reports (CSV + Charts)")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:
            if choice == "1":
                emp_id = input("Employee ID: ").strip()
                name = input("Employee Name: ").strip()
                position = input("Position: ").strip()
                department = input("Department: ").strip()
                salary = float(input("Salary (INR): ").strip())
                hire_date = input("Hire Date (YYYY-MM-DD): ").strip()
                manager.add_employee(emp_id, name, position, department, salary, hire_date)
                print("✓ Employee added successfully.")

            elif choice == "2":
                emp_id = input("Employee ID to remove: ").strip()
                manager.remove_employee(emp_id)
                print("✓ Employee removed successfully.")

            elif choice == "3":
                emp_id = input("Employee ID to promote: ").strip()
                amount = float(input("Salary increase (INR): ").strip())
                new_salary = manager.promote_employee(emp_id, amount)
                print(f"✓ Employee promoted. New salary: ₹{new_salary:,.0f}")

            elif choice == "4":
                print_employees(manager)

            elif choice == "5":
                print_analytics_summary(manager.conn)

            elif choice == "6":
                export_reports(manager.conn, output_dir)

            elif choice == "7":
                print("Goodbye!")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as exc:
            print(f"Error: {exc}")
        except Exception as exc:
            print(f"Unexpected error: {exc}")


def run_demo(manager: EmployeeManager, output_dir: Path) -> None:
    """Non-interactive demo for portfolio reviewers."""
    print("\n=== DEMO MODE: Employee Management System ===\n")

    print("Step 1: Display initial employees")
    print_employees(manager)

    print("\nStep 2: Add new employee")
    manager.add_employee(
        "E009", "Ravi Kumar", "Data Analyst", "Engineering", 65000, "2024-06-01"
    )
    print("✓ Added E009 — Ravi Kumar (Data Analyst)")

    print("\nStep 3: Promote employee E001")
    new_sal = manager.promote_employee("E001", 10000)
    print(f"✓ Promoted E001. New salary: ₹{new_sal:,.0f}")

    print("\nStep 4: Updated employee list")
    print_employees(manager)

    print("\nStep 5: HR Analytics")
    print_analytics_summary(manager.conn)

    print("\nStep 6: Export reports")
    export_reports(manager.conn, output_dir)

    print("\nDemo complete.")


def main() -> None:
    project_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Employee Management System")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH, help="SQLite database path")
    parser.add_argument("--output", type=Path, default=project_root / "outputs", help="Report output dir")
    parser.add_argument("--demo", action="store_true", help="Run automated demo (non-interactive)")
    parser.add_argument("--seed", action="store_true", help="Force re-seed sample data")
    args = parser.parse_args()

    conn = get_connection(args.db)
    seeded = seed_database(conn, force=args.seed)
    if seeded:
        print(f"Seeded {seeded} sample employees.")

    manager = EmployeeManager(conn)

    if args.demo:
        run_demo(manager, args.output)
    else:
        interactive_menu(manager, args.output)

    conn.close()


if __name__ == "__main__":
    main()
