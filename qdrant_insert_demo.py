from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct

client = QdrantClient(path="./data/qdrant_db")

client.upsert(
    collection_name="banking_policies",
    points=[
        PointStruct(
            id=1,
            vector=[0.9, 0.1, 0.2],
            payload={
                "policy_id": "POL001",
                "category": "anomaly_detection",
                "text": "Transactions exceeding five times the "
                        "historical average must be reviewed."
            }
        ),
        PointStruct(
            id=2,
            vector=[0.2, 0.9, 0.3],
            payload={
                "policy_id": "POL002",
                "category": "account_security",
                "text": "Customer accounts must not be restricted "
                        "without human approval."
            }
        ),
        PointStruct(
            id=3,
            vector=[0.3, 0.2, 0.9],
            payload={
                "policy_id": "POL003",
                "category": "compliance",
                "text": "All suspicious transaction investigations "
                        "must be documented for audit purposes."
            }
        ),
        PointStruct(
            id=4,
            vector=[0.1, 0.9, 0.1],
            payload={
                "policy_id": "POL004",
                "category": "password_security",
                "text": "Employees must follow the password "
                        "security policy."
            }
        )
    ]
)

print("Total policies:",
      client.count(
          collection_name="banking_policies",
          exact=True
      ).count)

client.close()