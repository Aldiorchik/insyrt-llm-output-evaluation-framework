import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


import pandas as pd
import matplotlib.pyplot as plt

from sentence_transformers import SentenceTransformer
import umap


model = SentenceTransformer("all-MiniLM-L6-v2")

df = pd.read_csv("data/llm-outputs.csv")

embeddings = model.encode(df["text"].tolist())

reducer = umap.UMAP()

embedding_2d = reducer.fit_transform(embeddings)

plt.scatter(
    embedding_2d[:,0],
    embedding_2d[:,1]
)

plt.title("Embedding distribution of LLM outputs")

plt.show()