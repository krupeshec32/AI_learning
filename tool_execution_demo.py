import json
from langchain_aws import ChatBedrockConverse
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)
from tools import calculate_transaction_ratio
# Step 1: Initialize LLM
llm = ChatBedrockConverse(
    model="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    credentials_profile_name="ai-learning",
    temperature=0.1,
    max_tokens=300
)

# Step 2: Register available tools
available_tools = {
    "calculate_transaction_ratio": calculate_transaction_ratio
}

llm_with_tools = llm.bind_tools(
    list(available_tools.values())
)

# Step 3: Create message history
messages = [
    SystemMessage(
        content="You are a data analytics assistant. "
                "Use available tools for calculations."
    ),
    HumanMessage(
        content="Is a synthetic transaction of $7500 "
                "unusual compared to a historical "
                "average of $150?"
    )
]

# Step 4: First LLM invocation
response = llm_with_tools.invoke(messages)

print("\nSelected Tool Calls:")
print(response.tool_calls)

# Preserve the LLM response
messages.append(response)

# Step 5: Execute selected tools
for tool_call in response.tool_calls:

    tool_name = tool_call["name"]
    tool_args = tool_call["args"]
    tool_id = tool_call["id"]

    print("\nExecuting Tool:", tool_name)
    print("Arguments:", tool_args)

    if tool_name not in available_tools:
        raise ValueError(f"Unknown tool: {tool_name}")

    selected_tool = available_tools[tool_name]

    tool_result = selected_tool.invoke(tool_args)

    print("Tool Result:", tool_result)

    # Step 6: Send tool result back to LLM
    messages.append(
        ToolMessage(
            content=json.dumps(tool_result),
            tool_call_id=tool_id
        )
    )

# Step 7: Generate final response
if response.tool_calls:
    final_response = llm_with_tools.invoke(messages)
else:
    final_response = response

print("\nFinal AI Response:")
print(final_response.content)
