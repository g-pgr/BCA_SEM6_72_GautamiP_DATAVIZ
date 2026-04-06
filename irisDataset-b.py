import matplotlib.pyplot as plt
import numpy as np
data = np.random.randint(1, 100, 50)

data = list(data)
data.extend([200, 250])
plt.boxplot(data)
plt.show()