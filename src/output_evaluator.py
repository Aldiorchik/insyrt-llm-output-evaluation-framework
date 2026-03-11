import pandas as pd

def score_outputs(results):

    hallucinations = results["hallucination"].sum()
    total = len(results)

    reliability = 1 - hallucinations / total

    return {
        "total_outputs": total,
        "hallucinations": hallucinations,
        "reliability_score": reliability
    }