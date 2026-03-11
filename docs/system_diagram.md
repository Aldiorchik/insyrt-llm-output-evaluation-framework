```mermaid
flowchart LR

A[Prompt Framework] --> B[LLM Output Generation]

B --> C[Semantic Embedding Model]

C --> D[Reference Knowledge Base]

D --> E[Cosine Similarity Check]

E --> F[Hallucination Detection]

F --> G[Batch Evaluation Metrics]

G --> H[Analysis Report]
```