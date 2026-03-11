import pandas as pd
from hallucination_check import check_hallucinations


def evaluate_batch(output_path, fact_path):

    results = check_hallucinations(output_path, fact_path)

    hallucinations = results["hallucination"].sum()
    total = len(results)

    hallucination_rate = hallucinations / total

    summary = {
        "total_outputs": total,
        "hallucinations_detected": hallucinations,
        "hallucination_rate": hallucination_rate
    }

    return results, summary