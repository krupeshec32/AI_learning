
import logging

from llm_service import BedrockService


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

logger = logging.getLogger(__name__)


def main():

    try:
        service = BedrockService()

        transaction = {
            "customer_id": "C1001",
            "historical_average": 150,
            "current_amount": 7500
        }

        result = service.analyze_transaction(transaction)

        print("\nTransaction Analysis:")
        print(result.model_dump_json(indent=4))

    except Exception:
        logger.error("Application execution failed")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
