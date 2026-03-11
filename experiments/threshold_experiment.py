import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.hallucination_check import check_hallucinations


thresholds = [0.4, 0.5, 0.6, 0.7]

for t in thresholds:

    print(f"\nTesting threshold: {t}")

    results = check_hallucinations(
        "data/llm-outputs.csv",
        "data/reference_facts.csv",
        threshold=t
    )

    hallucinations = results["hallucination"].sum()

    print("Hallucinations detected:", hallucinations)