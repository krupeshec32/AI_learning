
import boto3
from botocore.exceptions import ClientError

# Step 1: Establish AWS session
session = boto3.Session(
    profile_name="ai-learning",
    region_name="us-east-1"
)

# Step 2: Create Bedrock Runtime client
client = session.client("bedrock-runtime")

# Step 3: Select foundation model
model_id = "amazon.nova-lite-v1:0"

# Step 4: Define user prompt
prompt = "Explain the difference between Generative AI and Agentic AI."

try:
    # Step 5: Invoke the LLM
    '''
    response = client.converse(
        modelId=model_id,
        messages=[
            {
                "role": "user",
                "content": [{"text": prompt}]
            }
        ],
        inferenceConfig={
            "maxTokens": 300,
            "temperature": 0.1
        }
    )
    '''
    response = client.converse(
        modelId=model_id,

        system=[
            {
                "text": (
                    "You are a data analytics assistant. "
                    "Analyze synthetic transaction data for "
                    "statistical anomalies. Explain your findings "
                    "using only the provided data."
                )
            }
        ],

        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "text": (
                            "Analyze this synthetic dataset:\n"
                            "Historical average amount: 150\n"
                            "Current transaction amount: 7500\n"
                            "Calculate the ratio between the "
                            "current amount and historical average. "
                            "Explain whether this is unusual."
                        )
                    }
                ]
            }
        ],

        inferenceConfig={
            "maxTokens": 500,
            "temperature": 0.1
        }
    )

    stop_reason = response["stopReason"]

    if stop_reason == "end_turn":
        answer = response["output"]["message"]["content"][0]["text"]
        print(answer)
    else:
        print(f"Model response incomplete: {stop_reason}")

    # Step 6: Extract response
    answer = response["output"]["message"]["content"][0]["text"]

    print("\nAI Response:")
    print(answer)

    print("\nToken Usage:")
    print(response["usage"])

    print("\nPerformance Metrics:")
    print(response["metrics"])

except ClientError as e:
    print("AWS Error:", e)
