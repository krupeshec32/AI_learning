from tools import get_customer_transaction_summary

result = get_customer_transaction_summary.invoke(
    {"customer_id": "C1001"}
)

print(result)