
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# Step 1: Define shared state
class TransactionState(TypedDict, total=False):
    customer_id: str
    historical_average: float
    current_amount: float
    transaction_ratio: float
    anomaly_detected: bool


# Step 2: Define calculation node
def calculate_ratio(state: TransactionState):

    print("Executing calculate_ratio node")

    ratio = (
        state["current_amount"]
        / state["historical_average"]
    )

    return {
        "transaction_ratio": ratio
    }


# Step 3: Define anomaly detection node
def detect_anomaly(state: TransactionState):

    print("Executing detect_anomaly node")

    return {
        "anomaly_detected": state["transaction_ratio"] > 5
    }


# Step 4: Create graph
workflow = StateGraph(TransactionState)


# Step 5: Register nodes
workflow.add_node("calculate_ratio", calculate_ratio)
workflow.add_node("detect_anomaly", detect_anomaly)


# Step 6: Define execution sequence
workflow.add_edge(START, "calculate_ratio")

workflow.add_edge(
    "calculate_ratio",
    "detect_anomaly"
)

workflow.add_edge("detect_anomaly", END)


# Step 7: Compile graph
app = workflow.compile()


# Step 8: Execute graph
result = app.invoke({
    "customer_id": "C1001",
    "historical_average": 150.0,
    "current_amount": 7500.0
})


# Step 9: Display final state
print("\nFinal State:")
print(result)
