import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pandas as pd
import matplotlib.pyplot as plt

from src.hallucination_check import check_hallucinations


thresholds = [0.3, 0.4, 0.5, 0.6, 0.7]

hallucination_rates = []

for t in thresholds:

    results = check_hallucinations(
        "data/llm-outputs.csv",
        "data/reference_facts.csv",
        threshold=t
    )

    hallucinations = results["hallucination"].sum()

    rate = hallucinations / len(results)

    hallucination_rates.append(rate)


plt.plot(thresholds, hallucination_rates)

plt.title("Hallucination detection sensitivity")

plt.xlabel("Similarity threshold")

plt.ylabel("Hallucination rate")

plt.show()

plt.savefig("reports/threshold_benchmark.png")