import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print("✅ Libraries working fine!")

# Small numpy test
arr = np.array([1, 2, 3, 4, 5])
print("Numpy Array:", arr)

# Small pandas test
data = {"Name": ["A", "B", "C"], "Score": [90, 85, 88]}
df = pd.DataFrame(data)
print("\nPandas DataFrame:\n", df)

# Small matplotlib test
plt.plot([1, 2, 3], [4, 5, 6])
plt.title("Matplotlib Test Graph")
plt.show()
