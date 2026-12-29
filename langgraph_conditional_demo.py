
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# Step 1: Define shared state
class TransactionState(TypedDict, total=False):
    customer_id: str
    historical_average: float | None
    current_amount: float
    transaction_ratio: float
    anomaly_detected: bool
    is_valid: bool
    error_message: str
    status: str


# Step 2: Validate data
def validate_data(state: TransactionState):

    print("Executing validate_data")

    average = state.get("historical_average")
    amount = state.get("current_amount")

    if average is None or average <= 0:
        return {
            "is_valid": False,
            "error_message": "Insufficient historical data"
        }

    if amount is None or amount < 0:
        return {
            "is_valid": False,
            "error_message": "Invalid transaction amount"
        }

    return {"is_valid": True}


# Step 3: Determine execution path
def route_transaction(state: TransactionState):

    if state["is_valid"]:
        return "valid"

    return "invalid"


# Step 4: Calculate ratio
def calculate_ratio(state: TransactionState):

    print("Executing calculate_ratio")

    ratio = (
        state["current_amount"]
        / state["historical_average"]
    )

    return {"transaction_ratio": ratio}


# Step 5: Detect anomaly
def detect_anomaly(state: TransactionState):

    print("Executing detect_anomaly")

    return {
        "anomaly_detected": state["transaction_ratio"] > 5,
        "status": "COMPLETED"
    }


# Step 6: Handle validation failure
def handle_error(state: TransactionState):

    print("Executing handle_error")

    return {"status": "VALIDATION_FAILED"}


# Step 7: Create workflow
workflow = StateGraph(TransactionState)


# Step 8: Register nodes
workflow.add_node("validate_data", validate_data)
workflow.add_node("calculate_ratio", calculate_ratio)
workflow.add_node("detect_anomaly", detect_anomaly)
workflow.add_node("handle_error", handle_error)


# Step 9: Define execution flow
workflow.add_edge(START, "validate_data")

workflow.add_conditional_edges(
    "validate_data",
    route_transaction,
    {
        "valid": "calculate_ratio",
        "invalid": "handle_error"
    }
)

workflow.add_edge("calculate_ratio", "detect_anomaly")
workflow.add_edge("detect_anomaly", END)
workflow.add_edge("handle_error", END)


# Step 10: Compile graph
app = workflow.compile()


# Step 11: Execute graph

#Valid
'''
result = app.invoke({
    "customer_id": "C1001",
    "historical_average": 150.0,
    "current_amount": 7500.0
})
'''

# Zero historical_average
result = app.invoke({
    "customer_id": "C1003",
    "historical_average": 0.0,
    "current_amount": 500.0
})

print("\nFinal State:")
print(result)

