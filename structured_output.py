import boto3
import json
from models import TransactionAnalysis
from pydantic import ValidationError

session = boto3.Session(
    profile_name="ai-learning",
    region_name="us-east-1"
)

client = session.client("bedrock-runtime")

model_id = "amazon.nova-lite-v1:0"

# Synthetic transaction data
transaction = {
    "customer_id": "C1001",
    "historical_average": 150,
    "current_amount": 7500
}

# System prompt
system_prompt = """
You are a data analytics assistant.

Analyze the provided synthetic transaction data.

Return only valid JSON with the following fields:

{
    "customer_id": "string",
    "transaction_ratio": 0.0,
    "anomaly_detected": true,
    "explanation": "string",
    "recommended_action": "string"
}

For this exercise, flag a transaction as an anomaly
when its amount exceeds 5 times the historical average.

Use only the provided data.
Do not include markdown or additional text.
"""


def clean_json_response(text: str) -> str:
    text = text.strip()

    if text.startswith("```json") and text.endswith("```"):
        text = text[7:-3]

    elif text.startswith("```") and text.endswith("```"):
        text = text[3:-3]

    return text.strip()


response = client.converse(
    modelId=model_id,
    system=[{"text": system_prompt}],
    messages=[
        {
            "role": "user",
            "content": [
                {"text": json.dumps(transaction)}
            ]
        }
    ],
    inferenceConfig={
        "maxTokens": 300,
        "temperature": 0.1
    }
)

stop_reason = response["stopReason"]

print("Stop Reason:", stop_reason)

if stop_reason == "end_turn":

    answer = response["output"]["message"]["content"][0]["text"]

    try:
        cleaned_answer = clean_json_response(answer)

        result = TransactionAnalysis.model_validate_json(
            cleaned_answer
        )

        print("\nValidated AI Response:")
        print(result.model_dump_json(indent=4))

        print("\nCustomer ID:", result.customer_id)
        print("Transaction Ratio:", result.transaction_ratio)
        print("Anomaly Detected:", result.anomaly_detected)
        print("Recommended Action:", result.recommended_action)

    except ValidationError as e:
        print("Response validation failed:")
        print(e)

else:
    print("Model response incomplete:", stop_reason)

