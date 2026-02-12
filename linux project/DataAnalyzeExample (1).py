import pandas as pd
df = pd.read_csv(r'stats.csv')   #use your own directory/path here
df.head()
# Calculate simple stats
mean_salary = df['salary'].mean()
sum_salary = df['salary'].sum()
max_salary = df['salary'].max()
min_salary = df['salary'].min()
count_salary = df['salary'].count()
median_salary = df['salary'].median()
std_salary = df['salary'].std()
var_salary = df['salary'].var()

# Group by country and calculate sum and count
groupby_sum = df.groupby(['country']).sum()
groupby_count = df.groupby(['country']).count()

# Display simple stats
print(f"Mean salary: {mean_salary}")
print(f"Sum of salaries: {sum_salary}")
print(f"Maximum salary: {max_salary}")
print(f"Minimum salary: {min_salary}")
print(f"Count of salaries: {count_salary}")
print(f"Median salary: {median_salary}")
print(f"Standard deviation of salaries: {std_salary}")
print(f"Variance of salaries: {var_salary}")

# Display group by results
print(f"Sum of salaries, grouped by country:\n{groupby_sum}")
print(f"Count of salaries, grouped by country:\n{groupby_count}")