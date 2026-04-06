import matplotlib.pyplot as plt
import numpy as np

subjects = ["Math", "Science", "English", "CS"]
marks = [85, 90, 78, 88]
plt.pie(marks, labels=subjects, autopct='%1.1f%%')
plt.show()
plt.bar(subjects, marks)
plt.show()