
from langchain.agents import create_agent
from langchain_aws import ChatBedrockConverse

from tools import (
    calculate_transaction_ratio,
    get_customer_transaction_summary
)

# Step 1: Initialize LLM
llm = ChatBedrockConverse(
    model="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    credentials_profile_name="ai-learning",
    temperature=0.1,
    max_tokens=500
)

# Step 2: Register tools
available_tools = [
    get_customer_transaction_summary,
    calculate_transaction_ratio
]

# Step 3: Define system prompt
system_prompt = """
You are a banking data investigation assistant
working with synthetic transaction data.

When investigating a customer:

1. Retrieve the customer transaction summary.
2. If no transactions exist, report customer not found.
3. If historical average is missing or zero,
   report insufficient historical data.
4. Use the calculation tool to calculate the
   transaction ratio and determine anomaly status.
5. Generate an investigation report containing:
   - Customer ID
   - Total transactions
   - Historical average
   - Latest transaction amount
   - Transaction ratio
   - Anomaly status
   - Recommended action

Never invent transaction data.
Always use tools for calculations.
An anomaly is not proof of fraud.
"""

# Step 4: Create agent
agent = create_agent(
    model=llm,
    tools=available_tools,
    system_prompt=system_prompt
)


# Step 5: Execute agent
def main():

    user_question = input("Enter your question: ")

    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": user_question
                }
            ]
        },
        config={"recursion_limit": 15}
    )

    # Step 6: Display execution history
    for message in result["messages"]:

        print("\nMessage Type:", message.type)
        print("Content:", message.text)

        if getattr(message, "tool_calls", None):
            print("Tool Calls:", message.tool_calls)

    # Step 7: Display final response
    print("\nFINAL INVESTIGATION REPORT")
    print("=" * 50)
    print(result["messages"][-1].text)


if __name__ == "__main__":
    main()
