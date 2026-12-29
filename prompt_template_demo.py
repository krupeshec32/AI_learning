
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a banking data analytics assistant. "
        "Analyze synthetic transaction data using only "
        "the provided information."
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

messages = prompt.format_messages(
    customer_id="C1001",
    historical_average=150,
    current_amount=7500
)

for message in messages:
    print(f"\nMessage Type: {message.type}")
    print(message.content)
