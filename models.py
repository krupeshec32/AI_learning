
from pydantic import BaseModel, Field, ConfigDict


class TransactionAnalysis(BaseModel):

    model_config = ConfigDict(
        strict=True,
        extra="forbid"
    )

    customer_id: str = Field(min_length=1)

    transaction_ratio: float = Field(
        ge=0,
        allow_inf_nan=False
    )

    anomaly_detected: bool

    explanation: str = Field(min_length=1)

    recommended_action: str = Field(min_length=1)
