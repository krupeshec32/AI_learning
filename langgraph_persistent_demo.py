
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from database import DatabaseService
from tools import calculate_transaction_ratio
import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver

# Step 1: Define shared state
class TransactionState(TypedDict, total=False):
    customer_id: str
    total_transactions: int
    historical_average: float | None
    current_amount: float | None
    transaction_ratio: float
    anomaly_detected: bool
    threshold: int
    is_valid: bool
    error_message: str
    status: str


# Step 2: Retrieve data from SQLite
def retrieve_data(state: TransactionState):

    print("Executing retrieve_data")

    db = DatabaseService()

    result = db.get_customer_transaction_summary(
        state["customer_id"]
    )

    return result


# Step 3: Validate retrieved data
def validate_data(state: TransactionState):

    print("Executing validate_data")

    if state["total_transactions"] == 0:
        return {
            "is_valid": False,
            "error_message": "No completed transactions found"
        }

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


# Step 4: Conditional routing
def route_transaction(state: TransactionState):

    if state["is_valid"]:
        return "valid"

    return "invalid"


# Step 5: Reuse existing calculation tool
def calculate_anomaly(state: TransactionState):

    print("Executing calculate_anomaly")

    result = calculate_transaction_ratio.invoke({
        "current_amount": state["current_amount"],
        "historical_average": state["historical_average"]
    })

    return {
        **result,
        "status": "COMPLETED"
    }


# Step 6: Handle validation failure
def handle_error(state: TransactionState):

    print("Executing handle_error")

    return {"status": "VALIDATION_FAILED"}


# Step 7: Create workflow
workflow = StateGraph(TransactionState)


# Step 8: Register nodes
workflow.add_node("retrieve_data", retrieve_data)
workflow.add_node("validate_data", validate_data)
workflow.add_node("calculate_anomaly", calculate_anomaly)
workflow.add_node("handle_error", handle_error)


# Step 9: Define edges
workflow.add_edge(START, "retrieve_data")
workflow.add_edge("retrieve_data", "validate_data")

workflow.add_conditional_edges(
    "validate_data",
    route_transaction,
    {
        "valid": "calculate_anomaly",
        "invalid": "handle_error"
    }
)

workflow.add_edge("calculate_anomaly", END)
workflow.add_edge("handle_error", END)


# Step 10: Compile workflow
#app = workflow.compile()
#using memory checkpoint
conn = sqlite3.connect(
    "data/checkpoints.db",
    check_same_thread=False
)

memory = SqliteSaver(conn)

app = workflow.compile(
    checkpointer=memory
)


# Step 11: Execute workflow
'''
if __name__ == "__main__":

    customer_id = input("Enter Customer ID: ").strip()

    result = app.invoke({
        "customer_id": customer_id
    })

    print("\nFinal State:")
    print(result)
'''
#Execute with memory checkpoint


if __name__ == "__main__":
    config = {
        "configurable": {
            "thread_id": "investigation-001"
        }
    }
    try:
        saved_state = app.get_state(config)

        if saved_state.values:

            print("\nExisting checkpoint found!")
            print("\nRestored State:")
            print(saved_state.values)

        else:

            print("\nNo checkpoint found.")
            print("Starting new investigation...")

            result = app.invoke(
                {"customer_id": "C1001"},
                config=config
            )

            print("\nFinal Result:")
            print(result)

    finally:
        conn.close()