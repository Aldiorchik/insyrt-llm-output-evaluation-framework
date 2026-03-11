from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

model = SentenceTransformer("all-MiniLM-L6-v2")

def check_hallucinations(output_path, fact_path, threshold=0.55):

    outputs = pd.read_csv(output_path)
    facts = pd.read_csv(fact_path)

    texts = outputs["text"].tolist()
    reference = facts["fact"].tolist()

    text_emb = model.encode(texts)
    fact_emb = model.encode(reference)

    results = []

    for i, t in enumerate(texts):

        sim = cosine_similarity([text_emb[i]], fact_emb)
        score = sim.max()

        hallucination = score < threshold

        results.append({
            "text": t,
            "similarity": float(score),
            "hallucination": hallucination
        })

    return pd.DataFrame(results)