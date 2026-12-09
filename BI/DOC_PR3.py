
import pandas as pd

data = {
    'Person': ['Amit', 'Rahul', 'Priya', 'Amit', 'Rahul', 'Priya'],
    'Sales': [2000, 3000, 4000, 2500, 3500, 1500],
    'Quarter': ['Q1', 'Q1', 'Q2', 'Q2', 'Q3', 'Q3'],
    'Country': ['India', 'USA', 'India', 'USA', 'India', 'USA']
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

print("\n1. Country-wise Total Sales:")
print(df.groupby('Country')['Sales'].sum())

print("\n2. Sales by Person and Country:")
print(df.groupby(['Person', 'Country'])['Sales'].sum())

print("\n3. Maximum Individual Sale by Country:")
print(df.groupby('Country')['Sales'].max())



import pandas as pd

data = {
    'stud_names': ['Amit', 'Rahul', 'Priya', 'Neha', 'Raj', 'Sneha'],
    'category': ['Online', 'Offline', 'Online', 'Offline', 'Online', 'Online'],
    'gender': ['Male', 'Male', 'Female', 'Female', 'Male', 'Female'],
    'Fees': [5000, 4000, 5000, 4500, 5000, 5000]
}

df = pd.DataFrame(data)

print("Student Data:")
print(df)

print("\nOnline/Offline Count:")
result = df['category'].value_counts()
print(result)

ratio = result['Online'] / result['Offline']

print("\nOnline/Offline Ratio:", ratio)
