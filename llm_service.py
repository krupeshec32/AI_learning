
import boto3
import json
import logging
import math

from botocore.config import Config
from botocore.exceptions import BotoCoreError, ClientError
from pydantic import ValidationError
from models import TransactionAnalysis
logger = logging.getLogger(__name__)

class BedrockService:

    def __init__(
        self,
        profile_name="ai-learning",
        region_name="us-east-1",
        model_id="amazon.nova-lite-v1:0",
        client=None
    ):

        self.model_id = model_id
        if client is not None:
            self.client = client
        else:
            session = boto3.Session(
                profile_name=profile_name,
                region_name=region_name
            )
            config = Config(
                connect_timeout=5,
                read_timeout=30,
                retries={
                    "max_attempts": 2,
                    "mode": "standard"
                }
            )

            self.client = session.client(
                "bedrock-runtime",
                config=config
            )

        logger.info(
            "Bedrock service initialized. Model: %s",
            self.model_id
        )

    @staticmethod
    def clean_json_response(text: str) -> str:

        text = text.strip()

        if text.startswith("```json") and text.endswith("```"):
            text = text[7:-3]

        elif text.startswith("```") and text.endswith("```"):
            text = text[3:-3]

        return text.strip()

    def analyze_transaction(
        self,
        transaction: dict
    ) -> TransactionAnalysis:

        system_prompt = """
        You are a data analytics assistant.

        Analyze the provided synthetic transaction data.

        Return only valid JSON with these fields:

        {
            "customer_id": "string",
            "transaction_ratio": 0.0,
            "anomaly_detected": true,
            "explanation": "string",
            "recommended_action": "string"
        }

        Flag an anomaly when the current amount
        exceeds 5 times the historical average.

        Use only the provided data.
        Do not include markdown or additional text.
        """

        try:
            logger.info("Invoking Bedrock model")

            response = self.client.converse(
                modelId=self.model_id,
                system=[{"text": system_prompt}],
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"text": json.dumps(transaction)}
                        ]
                    }
                ],
                inferenceConfig={
                    "maxTokens": 300,
                    "temperature": 0.1
                }
            )

            usage = response.get("usage", {})
            metrics = response.get("metrics", {})

            logger.info(
                "Input tokens: %s | Output tokens: %s | "
                "Total tokens: %s | Latency: %s ms",
                usage.get("inputTokens"),
                usage.get("outputTokens"),
                usage.get("totalTokens"),
                metrics.get("latencyMs")
            )

            stop_reason = response["stopReason"]

            if stop_reason != "end_turn":
                raise RuntimeError(
                    f"Model response incomplete: {stop_reason}"
                )

            answer = response["output"]["message"]["content"][0]["text"]

            cleaned_answer = self.clean_json_response(answer)

            result = TransactionAnalysis.model_validate_json(
                cleaned_answer
            )

            logger.info("Response schema validation successful")

            expected_ratio = (
                    transaction["current_amount"]
                    / transaction["historical_average"]
            )

            expected_anomaly = expected_ratio > 5

            if result.customer_id != transaction["customer_id"]:
                raise RuntimeError("Customer ID mismatch")

            if not math.isclose(
                    result.transaction_ratio,
                    expected_ratio,
                    rel_tol=1e-6
            ):
                raise RuntimeError("Incorrect transaction ratio")

            if result.anomaly_detected != expected_anomaly:
                raise RuntimeError("Incorrect anomaly classification")

            logger.info("Business-rule validation successful")

            return result

        except ClientError as e:
            logger.error(
                "AWS API error: %s",
                e.response["Error"]["Code"]
            )
            raise

        except BotoCoreError:
            logger.error("AWS SDK or connection error")
            raise

        except ValidationError:
            logger.error("LLM response schema validation failed")
            raise

        except RuntimeError as e:
            logger.error("Model execution failed: %s", e)
            raise
