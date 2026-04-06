import pandas as pd
df = pd.read_csv("heights_weights.csv")

df["BMI"] = df["Weight"] / (df["Height"] ** 2)
print(df.head())