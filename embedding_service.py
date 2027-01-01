import boto3
import json


class EmbeddingService:

    def __init__(
        self,
        profile_name="ai-learning",
        region_name="us-east-1",
        model_id="amazon.titan-embed-text-v2:0",
        dimensions=1024,
        client=None
    ):

        self.model_id = model_id
        self.dimensions = dimensions

        if client is not None:
            self.client = client
        else:
            session = boto3.Session(
                profile_name=profile_name,
                region_name=region_name
            )

            self.client = session.client(
                "bedrock-runtime"
            )

    def generate_embedding(
        self,
        text: str
    ) -> list[float]:

        if not text or not text.strip():
            raise ValueError("Text cannot be empty")

        response = self.client.invoke_model(
            modelId=self.model_id,
            contentType="application/json",
            accept="application/json",
            body=json.dumps({
                "inputText": text,
                "dimensions": self.dimensions,
                "normalize": True
            })
        )

        result = json.loads(
            response["body"].read()
        )

        embedding = result["embedding"]

        if len(embedding) != self.dimensions:
            raise ValueError(
                "Unexpected embedding dimensions"
            )

        return embedding