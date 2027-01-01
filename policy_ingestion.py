import uuid

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct
)

from embedding_service import EmbeddingService
COLLECTION_NAME = "banking_policies_v2"
embedding_service = EmbeddingService()
client = QdrantClient(path="./data/qdrant_db")


def generate_point_id(document_id, chunk_id):

    unique_key = f"{document_id}:{chunk_id}"
    return str(
        uuid.uuid5(
            uuid.NAMESPACE_URL,
            unique_key
        )
    )


policies = [
    {
        "document_id": "POL001",
        "chunk_id": 1,
        "category": "anomaly_detection",
        "text": "Transactions exceeding five times the "
                "historical average must be reviewed."
    },
    {
        "document_id": "POL002",
        "chunk_id": 1,
        "category": "account_security",
        "text": "Customer accounts must not be restricted "
                "without human approval."
    },
    {
        "document_id": "POL003",
        "chunk_id": 1,
        "category": "compliance",
        "text": "All suspicious transaction investigations "
                "must be documented for audit purposes."
    },
    {
        "document_id": "POL004",
        "chunk_id": 1,
        "category": "password_security",
        "text": "Employees must follow the password "
                "security policy."
    }
]

try:

    if not client.collection_exists(COLLECTION_NAME):

        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=embedding_service.dimensions,
                distance=Distance.COSINE
            )
        )

    points = []

    for policy in policies:

        print("Processing:", policy["document_id"])

        embedding = embedding_service.generate_embedding(
            policy["text"]
        )

        point_id = generate_point_id(
            policy["document_id"],
            policy["chunk_id"]
        )

        point = PointStruct(
            id=point_id,
            vector=embedding,
            payload=policy
        )

        points.append(point)

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print(
        "Total policies:",
        client.count(
            collection_name=COLLECTION_NAME,
            exact=True
        ).count
    )

finally:
    client.close()