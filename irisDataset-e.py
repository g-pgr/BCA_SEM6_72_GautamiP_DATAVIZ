import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
iris = pd.read_csv("iris.csv")

iris["species"].value_counts().plot(kind="pie", autopct='%1.1f%%')
plt.show()