
from math import isqrt
from time import perf_counter
from statistics import median
import csv

# Fixed educational dataset: maximum 34 bits.
samples = [
    3233,
    1022117,
    100160063,
    10002200057
]

results = []

for n in samples:
    timings = []

    for repeat in range(7):
        start = perf_counter()
        checks = 0

        for candidate in range(2, isqrt(n) + 1):
            checks += 1

            if n % candidate == 0:
                break

        timings.append(perf_counter() - start)

    elapsed_ms = median(timings) * 1000

    result = [
        n,
        n.bit_length(),
        checks,
        elapsed_ms
    ]

    results.append(result)

    print(
        f"Bits: {n.bit_length():2d} | "
        f"Checks: {checks:6d} | "
        f"Median time: {elapsed_ms:.4f} ms"
    )

with open("benchmark_results.csv", "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow([
        "Integer",
        "Bit_Length",
        "Operations",
        "Median_Time_ms"
    ])

    writer.writerows(results)

print("Results saved to benchmark_results.csv")
