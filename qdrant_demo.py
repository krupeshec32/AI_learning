from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

client = QdrantClient(path="./data/qdrant_db")

collection_name = "banking_policies"

if not client.collection_exists(collection_name):

    client.create_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(
            size=3,
            distance=Distance.COSINE
        )
    )

print(client.get_collections())

client.close()