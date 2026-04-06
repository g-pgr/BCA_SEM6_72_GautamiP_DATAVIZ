import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load dataset
iris = pd.read_csv("iris.csv")

iris["species"].value_counts().plot(kind="bar")
plt.title("Species Frequency")
plt.show()