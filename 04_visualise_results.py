
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

Path("graphs").mkdir(exist_ok=True)

df = pd.read_csv("benchmark_results.csv")

plt.figure(figsize=(10, 6))

plt.plot(
    df["Bit_Length"],
    df["Median_Time_ms"],
    marker="o",
    linewidth=2
)

plt.yscale("log")
plt.title("RSA Factorisation Complexity - Trial Division")
plt.xlabel("Integer Size (bits)")
plt.ylabel("Median Execution Time (ms)")
plt.grid(True, which="both", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "graphs/factorisation_complexity.png",
    dpi=300
)

plt.close()

plt.figure(figsize=(10, 6))

plt.plot(
    df["Bit_Length"],
    df["Operations"],
    marker="s",
    linewidth=2
)

plt.yscale("log")
plt.title("Integer Factorisation - Computational Workload")
plt.xlabel("Integer Size (bits)")
plt.ylabel("Divisibility Checks")
plt.grid(True, which="both", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "graphs/computational_workload.png",
    dpi=300
)

plt.close()

print("[+] Scientific graphs generated successfully.")
