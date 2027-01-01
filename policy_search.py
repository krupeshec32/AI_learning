from qdrant_client import QdrantClient
from embedding_service import EmbeddingService


embedding_service = EmbeddingService()

client = QdrantClient(path="./data/qdrant_db")


try:

    question = input("Enter your question: ").strip()

    query_vector = embedding_service.generate_embedding(
        question
    )

    results = client.query_points(
        collection_name="banking_policies_v2",
        query=query_vector,
        limit=3
    )

    for point in results.points:

        print("\nDocument ID:",
              point.payload["document_id"])

        print("Category:",
              point.payload["category"])

        print("Policy:",
              point.payload["text"])

        print("Similarity:",
              round(point.score, 4))

finally:
    client.close()