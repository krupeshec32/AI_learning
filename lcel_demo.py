
from langchain_aws import ChatBedrockConverse
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Step 1: Initialize LLM
llm = ChatBedrockConverse(
    model="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    credentials_profile_name="ai-learning",
    temperature=0.1,
    max_tokens=300
)

# Step 2: Create reusable prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a banking data analytics assistant. "
        "Use only the provided synthetic data."
    ),
    (
        "human",
        """
        Customer ID: {customer_id}
        Historical Average: {historical_average}
        Current Amount: {current_amount}

        Calculate the transaction ratio.
        Flag an anomaly if the ratio exceeds 5.
        Explain your findings in three sentences.
        """
    )
])

# Step 3: Initialize output parser
output_parser = StrOutputParser()

# Step 4: Build LCEL chain
chain = prompt | llm | output_parser

# Step 5: Execute the chain
result = chain.invoke({
    "customer_id": "C1001",
    "historical_average": 150,
    "current_amount": 7500
})

print("\nTransaction Analysis:")
print(result)

print("\nOutput Type:")
print(type(result))
