import pandas as pd

# Load cleaned dataset
df = pd.read_csv("Data/WA_Fn-UseC_-HR-Employee-Attrition.csv")

print("=" * 50)
print("HR ANALYTICS - EXPLORATORY DATA ANALYSIS")
print("=" * 50)

# Basic Information
print(f"\nTotal Employees: {len(df)}")
print(f"Total Columns: {len(df.columns)}")

# Attrition
print("\nAttrition Distribution")
print(df["Attrition"].value_counts())

# Department
print("\nEmployees by Department")
print(df["Department"].value_counts())

# Gender
print("\nEmployees by Gender")
print(df["Gender"].value_counts())

# Job Role
print("\nEmployees by Job Role")
print(df["JobRole"].value_counts())

# Average Values
print("\nAverage Age:", round(df["Age"].mean(), 2))
print("Average Monthly Income:", round(df["MonthlyIncome"].mean(), 2))
print("Average Years at Company:", round(df["YearsAtCompany"].mean(), 2))

# Attrition by Department
print("\nAttrition by Department")
print(pd.crosstab(df["Department"], df["Attrition"]))

# Attrition by Gender
print("\nAttrition by Gender")
print(pd.crosstab(df["Gender"], df["Attrition"]))