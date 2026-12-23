
from models import TransactionAnalysis
from pydantic import ValidationError

data = {
    "customer_id": "C1001",
    "transaction_ratio": 50.0,
    "anomaly_detected": True,
    "explanation": "Transaction amount is unusual.",
    "recommended_action": "Manual review"
}

try:
    result = TransactionAnalysis.model_validate(data)

    print("Validation successful")
    print(result.model_dump_json(indent=4))

    print("\nCustomer ID:", result.customer_id)
    print("Transaction Ratio:", result.transaction_ratio)
    print("Anomaly Detected:", result.anomaly_detected)

except ValidationError as e:
    print("Validation failed")
    print(e)
