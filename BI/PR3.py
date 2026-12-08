import pandas as pd

# Read employee data from CSV
df = pd.read_csv("employee_data.csv")

print("ORIGINAL EMPLOYEE DATA")
print(df)

# GROUP BY: total salary in each department
print("\\nTOTAL SALARY BY DEPARTMENT")
dept_salary = df.groupby("Department")["Salary"].sum()
print(dept_salary)

# GROUP BY: average salary by gender
print("\\nAVERAGE SALARY BY GENDER")
gender_salary = df.groupby("Gender")["Salary"].mean()
print(gender_salary)

# PIVOT TABLE: department-wise salary by gender
print("\\nPIVOT TABLE: DEPARTMENT vs GENDER")
pivot = pd.pivot_table(
    df,
    values="Salary",
    index="Department",
    columns="Gender",
    aggfunc="mean",
    fill_value=0
)
print(pivot)
