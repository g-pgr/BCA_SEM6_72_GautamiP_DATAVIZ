import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
iris = pd.read_csv("iris.csv")

plt.scatter(iris["sepal_length"], iris["sepal_width"])
plt.xlabel("Sepal Length")
plt.ylabel("Sepal Width")
plt.show()