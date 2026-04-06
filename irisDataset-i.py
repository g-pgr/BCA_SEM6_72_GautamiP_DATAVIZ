import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
iris = pd.read_csv("iris.csv")

sns.boxplot(x="species", y="sepal_length", data=iris)
plt.show()
sns.boxplot(x="species", y="sepal_width", data=iris)
plt.show()
sns.boxplot(x="species", y="petal_length", data=iris)
plt.show()
sns.boxplot(x="species", y="petal_width", data=iris)
plt.show()