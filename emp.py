import pandas as pd
data = {
    "EmpID": [101, 102, 103, 104, 105],
    "EmpName": ["Ravi","Priya","kiran","Sita","Arun"],
    "Salary": [25000, 35000, 40000, 30000, 45000],
}
df = pd.DataFrame(data)
print(df)
df.to_csv("emp.csv",index=False)
print("Dataset created successfully")
new_record = {
    "EmpID": 106,
    "EmpName": "Anu",
    "Salary": None,
}
df.loc[len(df)] = new_record
df.to_csv("emp.csv",index=False)
print(df)
print("new employee record added successfully")