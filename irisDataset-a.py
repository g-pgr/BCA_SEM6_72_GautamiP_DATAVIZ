import matplotlib.pyplot as plt
import numpy as np
data = np.random.randint(1, 100, 50)

plt.plot(data)
plt.show()
plt.scatter(range(50), data)
plt.show()
plt.hist(data)
plt.show()
plt.boxplot(data)
plt.show()