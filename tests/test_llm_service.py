
import json
import pytest

from unittest.mock import Mock
from pydantic import ValidationError
from llm_service import BedrockService


# Test 1: Successful response
def test_analyze_transaction():

    mock_client = Mock()

    mock_response = {
        "customer_id": "C1001",
        "transaction_ratio": 50.0,
        "anomaly_detected": True,
        "explanation": "Transaction exceeds threshold.",
        "recommended_action": "Manual review"
    }

    mock_client.converse.return_value = {
        "stopReason": "end_turn",
        "output": {
            "message": {
                "content": [
                    {"text": json.dumps(mock_response)}
                ]
            }
        },
        "usage": {
            "inputTokens": 100,
            "outputTokens": 50,
            "totalTokens": 150
        },
        "metrics": {
            "latencyMs": 400
        }
    }

    service = BedrockService(client=mock_client)

    transaction = {
        "customer_id": "C1001",
        "historical_average": 150,
        "current_amount": 7500
    }

    result = service.analyze_transaction(transaction)

    assert result.customer_id == "C1001"
    assert result.transaction_ratio == 50.0
    assert result.anomaly_detected is True

    mock_client.converse.assert_called_once()


# Test 2: Invalid JSON response
def test_invalid_json_response():

    mock_client = Mock()

    mock_client.converse.return_value = {
        "stopReason": "end_turn",
        "output": {
            "message": {
                "content": [
                    {"text": "This is not valid JSON"}
                ]
            }
        }
    }

    service = BedrockService(client=mock_client)

    transaction = {
        "customer_id": "C1001",
        "historical_average": 150,
        "current_amount": 7500
    }

    with pytest.raises(ValidationError):
        service.analyze_transaction(transaction)


# Test 3: Content filtering
def test_content_filtered_response():

    mock_client = Mock()

    mock_client.converse.return_value = {
        "stopReason": "content_filtered"
    }

    service = BedrockService(client=mock_client)

    transaction = {
        "customer_id": "C1001",
        "historical_average": 150,
        "current_amount": 7500
    }

    with pytest.raises(
        RuntimeError,
        match="Model response incomplete"
    ):
        service.analyze_transaction(transaction)

    mock_client.converse.assert_called_once()
