"""HR analytics and reporting for data analyst portfolio."""

from __future__ import annotations

import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def employees_to_dataframe(conn: sqlite3.Connection) -> pd.DataFrame:
    return pd.read_sql_query("SELECT * FROM employees", conn)


def print_analytics_summary(conn: sqlite3.Connection) -> None:
    df = employees_to_dataframe(conn)

    print("\n=== HR Analytics Summary ===")
    print(f"Total employees: {len(df)}")
    print(f"Average salary: ₹{df['salary'].mean():,.0f}")
    print(f"Highest paid: {df.loc[df['salary'].idxmax(), 'name']} (₹{df['salary'].max():,.0f})")
    print(f"Lowest paid: {df.loc[df['salary'].idxmin(), 'name']} (₹{df['salary'].min():,.0f})")

    print("\n=== Employees by Department ===")
    dept_counts = df.groupby("department").agg(
        headcount=("id", "count"),
        avg_salary=("salary", "mean"),
        total_payroll=("salary", "sum"),
    ).round(0)
    print(dept_counts.to_string())

    print("\n=== Salary by Position ===")
    print(df.groupby("position")["salary"].mean().sort_values(ascending=False).round(0).to_string())


def export_reports(conn: sqlite3.Connection, output_dir: Path) -> None:
    """Export CSV data and salary visualizations."""
    output_dir.mkdir(parents=True, exist_ok=True)
    df = employees_to_dataframe(conn)

    df.to_csv(output_dir / "employees_export.csv", index=False)

    dept_summary = df.groupby("department").agg(
        headcount=("id", "count"),
        avg_salary=("salary", "mean"),
        total_payroll=("salary", "sum"),
    ).reset_index()
    dept_summary.to_csv(output_dir / "department_summary.csv", index=False)

    sns.set_theme(style="whitegrid")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    sns.barplot(data=dept_summary, x="department", y="avg_salary", hue="department", ax=axes[0], palette="Blues_d", legend=False)
    axes[0].set_title("Average Salary by Department")
    axes[0].set_xlabel("Department")
    axes[0].set_ylabel("Avg Salary (INR)")
    axes[0].tick_params(axis="x", rotation=20)

    sns.countplot(data=df, x="department", hue="department", ax=axes[1], palette="Set2", legend=False)
    axes[1].set_title("Headcount by Department")
    axes[1].set_xlabel("Department")
    axes[1].tick_params(axis="x", rotation=20)

    fig.tight_layout()
    fig.savefig(output_dir / "hr_analytics_charts.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    print(f"\nReports exported to: {output_dir.resolve()}")
