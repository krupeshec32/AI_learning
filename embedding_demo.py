import boto3
import json

session = boto3.Session(
    profile_name="ai-learning",
    region_name="us-east-1"
)

client = session.client("bedrock-runtime")
model_id = "amazon.titan-embed-text-v2:0"
text = (
    "Transactions exceeding five times the "
    "historical average must be reviewed."
)

response = client.invoke_model(
    modelId=model_id,
    contentType="application/json",
    accept="application/json",
    body=json.dumps({
        "inputText": text,
        "dimensions": 1024,
        "normalize": True
    })
)

result = json.loads(response["body"].read())
embedding = result["embedding"]

print("Original Text:", text)
print("Vector Dimensions:", len(embedding))
print("First 10 Values:", embedding[:10])
print("Input Tokens:", result["inputTextTokenCount"])