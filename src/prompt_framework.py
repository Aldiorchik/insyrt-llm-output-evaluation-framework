def build_prompt(topic):

    prompt = f"""
Write an analytical press summary.

Topic: {topic}

Constraints:
- neutral tone
- fact-based claims
- no speculation
"""

    return prompt