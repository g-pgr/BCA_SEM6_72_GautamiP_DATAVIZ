import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
iris = pd.read_csv("iris.csv")

plt.scatter(iris["petal_length"], iris["petal_width"])
plt.xlabel("Petal Length")
plt.ylabel("Petal Width")
plt.show()
