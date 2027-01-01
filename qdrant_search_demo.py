from qdrant_client import QdrantClient

client = QdrantClient(path="./data/qdrant_db")

query_vector = [0.95, 0.1, 0.2]

results = client.query_points(
    collection_name="banking_policies",
    query=query_vector,
    limit=3
)

for point in results.points:
    print("\nPoint ID:", point.id)
    print("Policy ID:", point.payload["policy_id"])
    print("Policy:", point.payload["text"])
    print("Similarity Score:", round(point.score, 4))

client.close()