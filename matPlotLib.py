import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("marks.csv")

names = df["Name"]
marks = df["Marks"]

# Scatter Plot
plt.scatter(names, marks)
plt.title("Scatter Plot")
plt.show()

# Line Chart
plt.plot(names, marks)
plt.title("Line Chart")
plt.show()

# Bar Chart
plt.bar(names, marks)
plt.title("Bar Chart")
plt.show()

# Histogram
plt.hist(marks)
plt.title("Histogram")
plt.show()