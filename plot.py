import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results.csv")

df.plot(x="dataset", y=["quick","heap","merge","numpy"], kind="bar")

plt.ylabel("time")
plt.title("sorting benchmark")

plt.tight_layout()
plt.savefig("chart.png")

plt.show()