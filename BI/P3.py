
# Perform Online Analytical Processing (OLAP)

import pandas as pd

df = pd.read_csv('BI/employee_data.csv')

# Display Employee Data
# print(df)

# Create DataFrame Copy
# df_copy = df.copy()


# Employee Count Department Wise
# df_copy = df.groupby('Department')['Name'].count().reset_index()
# print(df_copy)


# Maximum Salary Branch Wise
# df_copy = df.groupby('Branch')['Salary'].max().reset_index()
# print(df_copy)


# Department and Branch Wise Employee Count
# df_copy = df.groupby(['Department', 'Branch'])['Name'].count().reset_index()
# print(df_copy)


# Pivot Table

# Branch Wise Department Employee Count
pivot1 = df.pivot_table(
    index='Branch',
    values='Name',
    columns='Department',
    aggfunc='count'
)

# Branch Wise Maximum Salary Department Wise
pivot2 = df.pivot_table(
    index='Branch',
    values='Salary',
    columns='Department',
    aggfunc='max'
)

# Branch Wise Gender Employee Count
pivot3 = df.pivot_table(
    index='Branch',
    values='Name',
    columns='Gender',
    aggfunc='count'
)

# Calculate Gender Ratio
pivot3['Pivot Gender Ratio'] = pivot3['Male'] / pivot3['Female']

print(pivot3)

# print(pivot1)
# print(pivot2)
