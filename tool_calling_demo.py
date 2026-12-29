
from langchain_aws import ChatBedrockConverse
from tools import calculate_transaction_ratio

# Initialize the LLM
llm = ChatBedrockConverse(
    model="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    credentials_profile_name="ai-learning",
    temperature=0.1,
    max_tokens=300
)

# Register available tools
llm_with_tools = llm.bind_tools([
    calculate_transaction_ratio
])

# User request
prompt = """
Use the available calculation tool to analyze
a synthetic transaction.

Current amount: 7500
Historical average: 150
"""

# Invoke the LLM
response = llm_with_tools.invoke(prompt)

print("\nAI Response:")
print(response.content)

print("\nTool Calls:")
print(response.tool_calls)

print("\nToken Usage:")
print(response.usage_metadata)
