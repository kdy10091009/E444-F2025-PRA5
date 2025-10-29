import pandas as pd
import matplotlib.pyplot as plt

files = [
    "fake1_latency.csv",
    "fake2_latency.csv",
    "real1_latency.csv",
    "real2_latency.csv",
]

data = []
labels = []

for file in files:
    df = pd.read_csv(file)
    data.append(df["latency_ms"])
    labels.append(file.replace("_latency.csv", ""))

plt.boxplot(data, labels=labels)
plt.title("API Latency per Test Case (100 calls each)")
plt.ylabel("Latency (ms)")
plt.grid(True, linestyle="--", alpha=0.7)
plt.savefig("latency_boxplot.png")
plt.show()
