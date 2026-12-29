
from langchain_core.tools import tool
from database import DatabaseService


@tool
def calculate_transaction_ratio(
    current_amount: float,
    historical_average: float
) -> dict:
    """Calculate the transaction ratio and determine
    whether the transaction exceeds the anomaly threshold."""

    if historical_average <= 0:
        raise ValueError(
            "Historical average must be greater than zero"
        )

    if current_amount < 0:
        raise ValueError(
            "Current amount cannot be negative"
        )

    ratio = current_amount / historical_average

    return {
        "transaction_ratio": ratio,
        "anomaly_detected": ratio > 5,
        "threshold": 5
    }

@tool
def get_customer_transaction_summary(
    customer_id: str
) -> dict:
    """Retrieve a customer's latest completed transaction
    amount and historical average from the database.

    The historical average excludes the latest transaction.
    Use this tool when investigating a customer ID.
    """

    db = DatabaseService()

    return db.get_customer_transaction_summary(
        customer_id
    )
