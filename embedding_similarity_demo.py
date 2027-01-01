import numpy as np
from embedding_service import EmbeddingService


service = EmbeddingService()

sentences = [
    "Transactions exceeding five times the historical average must be reviewed.",
    "Unusually large customer payments require investigation.",
    "Employees must change their passwords regularly."
]

vectors = [
    service.generate_embedding(text)
    for text in sentences
]


def cosine_similarity(vector1, vector2):

    return np.dot(vector1, vector2) / (
        np.linalg.norm(vector1)
        * np.linalg.norm(vector2)
    )


print("Sentence 1 vs Sentence 2:")

print(
    cosine_similarity(vectors[0], vectors[1])
)

print("\nSentence 1 vs Sentence 3:")

print(
    cosine_similarity(vectors[0], vectors[2])
)
