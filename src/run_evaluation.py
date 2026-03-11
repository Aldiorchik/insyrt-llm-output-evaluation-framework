from hallucination_check import check_hallucinations
from quality_metrics import compute_quality_metrics

results = check_hallucinations(
    "data/llm_outputs.csv",
    "data/reference_facts.csv"
)

print("Evaluation results\n")

print(results)

metrics = compute_quality_metrics(results)

print("\nQuality metrics\n")

print(metrics)

from batch_evaluator import evaluate_batch

results, summary = evaluate_batch(
    "data/llm_outputs.csv",
    "data/reference_facts.csv"
)

print(results)

print("\nBatch evaluation summary")
print(summary)