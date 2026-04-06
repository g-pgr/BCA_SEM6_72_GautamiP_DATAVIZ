import pandas as pd
iris = pd.read_csv("iris.csv")

# Take sample
sample_data = iris.sample(2)
print("Sample Data:")
print(sample_data)
print("\nMaximum Values:")
print(iris.max(numeric_only=True))
print("\nMinimum Values:")
print(iris.min(numeric_only=True))
