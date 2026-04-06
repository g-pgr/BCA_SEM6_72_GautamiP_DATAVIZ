import pandas as pd
iris = pd.read_csv("iris.csv")

# Count of each species
print("Class Counts:")
print(iris["species"].value_counts())
# Mean
print("\nMean:")
print(iris.mean(numeric_only=True))
# Median
print("\nMedian:")
print(iris.median(numeric_only=True))