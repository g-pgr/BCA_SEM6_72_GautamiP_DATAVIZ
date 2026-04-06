import pandas as pd
df = pd.read_csv("heights_weights.csv")

print("Number of Observations:", df.shape[0])
print("Missing Values:")
print(df.isnull().sum())