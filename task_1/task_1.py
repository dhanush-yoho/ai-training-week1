from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Keep the CSV and generated charts next to this script.
FOLDER = Path(__file__).resolve().parent
SOURCE_FILE = Path(r"C:\Users\Dell\Desktop\Training\Python_training\11-12-2026\task_2\employees.csv")
if not SOURCE_FILE.exists():
    SOURCE_FILE = FOLDER / "employees.csv"
df = pd.read_csv(SOURCE_FILE)

# 1. Average salary by department (bar chart)
average_salary = df.groupby("department")["salary"].mean().sort_index()
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(average_salary.index, average_salary.values, color="cornflowerblue")
ax.set_title("Average Salary by Department")
ax.set_xlabel("Department")
ax.set_ylabel("Average salary")
ax.bar_label(bars, fmt="%.0f", padding=3)
fig.tight_layout()
fig.savefig(FOLDER / "average_salary_by_department.png", dpi=150)
plt.close(fig)

# 2. Salary distribution (histogram with five bins)
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["salary"], bins=5, color="seagreen", edgecolor="black")
ax.set_title("Distribution of Employee Salaries")
ax.set_xlabel("Salary")
ax.set_ylabel("Number of employees")
fig.tight_layout()
fig.savefig(FOLDER / "salary_histogram.png", dpi=150)
plt.close(fig)

# 3. Employee ID vs salary, with a different colour and legend per department
fig, ax = plt.subplots(figsize=(8, 5))
for department, group in df.groupby("department"):
    ax.scatter(group["id"], group["salary"], label=department, s=70)
ax.set_title("Employee ID vs Salary by Department")
ax.set_xlabel("Employee ID")
ax.set_ylabel("Salary")
ax.legend(title="Department")
fig.tight_layout()
fig.savefig(FOLDER / "employee_id_vs_salary.png", dpi=150)
plt.close(fig)

# 4. Monthly sales from January to June (line chart with markers)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(months, sales, marker="o", label="Monthly sales", color="darkorange")
ax.set_title("Monthly Sales (January to June)")
ax.set_xlabel("Month")
ax.set_ylabel("Sales")
ax.legend()
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig(FOLDER / "monthly_sales.png", dpi=150)
plt.close(fig)

print("Created four charts:")
print("- average_salary_by_department.png")
print("- salary_histogram.png")
print("- employee_id_vs_salary.png")
print("- monthly_sales.png")


