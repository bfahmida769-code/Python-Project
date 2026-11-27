import pandas as pd

data = {
    "Name": ["Amina", "Maya", "Lina", "Nora", "Sara"],
    "Department": ["Data", "Finance", "Data", "HR", "Finance"],
    "Salary": [52000, None, 68000, 45000, 60000],
    "Bonus": [5000, 4000, None, 3500, None]
}
df = pd.DataFrame(data)
df.to_excel("employee_data.xlsx", index=False)
print("File created: employee_data.xlsx")


# (i) Import the Excel file
df = pd.read_excel("employee_data.xlsx")

# (ii) Display number of missing values in each column
print("\nMissing values:")
print(df.isna().sum())

# (iii) Replace missing Salary with mean Salary
# Mean = (52000+68000+45000+60000)/4 = 56250
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# (iv) Replace missing Bonus with 0
df["Bonus"] = df["Bonus"].fillna(0)

# (v) Create Total_Pay = Salary + Bonus
df["Total_Pay"] = df["Salary"] + df["Bonus"]

# (vi) Create Pay_Level
def get_level(pay):
    if pay >= 60000:
        return "High"
    elif pay >= 50000:
        return "Medium"
    else:
        return "Low"

df["Pay_Level"] = df["Total_Pay"].apply(get_level)

# (vii) Sort rows by Total_Pay in descending order
df = df.sort_values(by="Total_Pay", ascending=False)

# (viii) Export result to cleaned_employee_data.xlsx without index
df.to_excel("cleaned_employee_data.xlsx", index=False)

print("\nFinal Result:")
print(df)
