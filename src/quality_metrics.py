import pandas as pd

def compute_quality_metrics(results):

    hallucinations = results["hallucination"].sum()

    total = len(results)

    reliability = 1 - hallucinations / total

    avg_similarity = results["similarity"].mean()

    return {
        "total_outputs": total,
        "hallucinations": hallucinations,
        "reliability_score": reliability,
        "avg_semantic_similarity": avg_similarity
    }