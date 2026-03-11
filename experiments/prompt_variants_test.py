import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pandas as pd

from src.prompt_framework import build_prompt
from src.hallucination_check import check_hallucinations


topics = [
    "AI in journalism",
    "automation of press writing",
    "LLM-generated news summaries"
]

prompts = []

for t in topics:
    prompts.append(build_prompt(t))


print("Generated prompts:\n")

for p in prompts:
    print(p)
    print("\n---\n")


results = check_hallucinations(
    "data/llm-outputs.csv",
    "data/reference_facts.csv"
)

print("\nEvaluation results\n")
print(results)