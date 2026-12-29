
from langchain_aws import ChatBedrockConverse

llm = ChatBedrockConverse(
    model="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    credentials_profile_name="ai-learning",
    temperature=0.1,
    max_tokens=300
)

response = llm.invoke(
    "Explain the difference between Generative AI "
    "and Agentic AI in three sentences."
)

print("\nAI Response:")
print(response.content)

print("\nToken Usage:")
print(response.usage_metadata)

print("\nResponse Metadata:")
print(response.response_metadata)
