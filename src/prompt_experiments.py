from prompt_framework import build_prompt

def generate_prompt_variants(topic):

    prompts = []

    prompts.append(build_prompt(topic))

    prompts.append(f"""
Write a concise analytical press summary.

Topic: {topic}

Requirements:
- fact-based statements
- avoid speculation
- professional journalistic tone
""")

    prompts.append(f"""
Create a structured analysis.

Topic: {topic}

Rules:
- factual accuracy
- neutral tone
- short paragraphs
""")

    return prompts