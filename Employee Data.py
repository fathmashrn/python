#Employee Data Analysis 

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# a) Create DataFrame
data = {
    'ID': [101, 102, 103, 104, 105],
    'Age': [25, 30, 35, 28, 40],
    'Experience': [2, 5, 10, 4, 15],
    'Salary': [25000, 40000, 60000, 35000, 80000],
    'Department': ['HR', 'IT', 'Sales', 'IT', 'HR']
}

df = pd.DataFrame(data)
print(df)

# b) Average salary
print("\nAverage Salary:")
print(df['Salary'].mean())

# c) Highest salary employee
print("\nHighest Salary Employee:")
print(df.loc[df['Salary'].idxmax()])

# d) Department-wise average salary
df.groupby('Department')['Salary'].mean().plot(kind='bar')
plt.title("Department-wise Average Salary")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.show()

# e) Pie chart
df['Department'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Employees in Each Department")
plt.ylabel("")
plt.show()

# f) Salary growth line chart
years = [2022, 2023, 2024, 2025, 2026]
salary = [25000, 30000, 35000, 40000, 45000]

plt.plot(years, salary, marker='o')
plt.title("Employee Salary Growth")
plt.xlabel("Year")
plt.ylabel("Salary")
plt.show()

# g) Salary distribution histogram
plt.hist(df['Salary'], bins=5)
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.show()

# h) Scatter plot
sns.scatterplot(data=df, x='Experience', y='Salary', hue='Department')
plt.title("Experience vs Salary")
plt.xlabel("Experience")
plt.ylabel("Salary")
plt.show()
