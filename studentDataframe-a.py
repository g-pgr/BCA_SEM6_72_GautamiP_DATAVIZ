import pandas as pd

# Create dataframe
data = {
"Name": ["Amit", "Priya", "Rahul", "Sneha", "Kiran"],
"Age": [21, 22, 20, 23, 21],
"Graduation_Percentage": [75, 88, 69, 91, 80]
}
df = pd.DataFrame(data)

# Average age and percentage
avg_age = df["Age"].mean()
avg_percentage = df["Graduation_Percentage"].mean()
print("Average Age:", avg_age)
print("Average Graduation Percentage:", avg_percentage)

# Basic statistics
print("\nBasic Statistics:")
print(df.describe())