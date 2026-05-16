import pandas as pd
import matplotlib.pyplot as plt


data = pd.read_csv("employees.csv")

print("Original Data:")
print(data)


data = data.drop_duplicates()


data['Department'] = data['Department'].fillna("Unknown")
data['Salary'] = data['Salary'].fillna(data['Salary'].mean())

print("\nCleaned Data:")
print(data)


data.to_excel("cleaned_report.xlsx", index=False)


department_count = data['Department'].value_counts()

plt.bar(department_count.index, department_count.values)

plt.xlabel("Department")
plt.ylabel("Employee Count")
plt.title("Department Wise Employees")

plt.show()

print("\nReport Generated Successfully")