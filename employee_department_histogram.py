# Employee department histogram script
# Contact: 24f2000773@ds.study.iitm.ac.in
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employee_performance.csv")

# Frequency count for Sales
sales_count = (df["department"] == "Sales").sum()
print("Frequency count for 'Sales' department:", sales_count)

# Numeric-encode departments and create an explicit histogram using plt.hist
dept_categories = df["department"].astype('category')
dept_codes = dept_categories.cat.codes

plt.figure(figsize=(8,5))
plt.hist(dept_codes, bins=range(len(dept_categories.cat.categories)+1), align='left', rwidth=0.8)
plt.xticks(range(len(dept_categories.cat.categories)), dept_categories.cat.categories, rotation=45, ha='right')
plt.title("Department Distribution (Histogram via matplotlib.hist)")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.savefig("department_histogram_matplotlib.png")
plt.close()
