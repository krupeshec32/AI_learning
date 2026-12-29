from tools import calculate_transaction_ratio

result = calculate_transaction_ratio.invoke({
    "current_amount": 7500,
    "historical_average": 150
})

print(result)