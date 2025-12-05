from pydantic import BaseModel, field_validator
from typing import List

class TradeRecord(BaseModel):
    TRADE_ID: str
    NOTIONAL_AMT: float
    CURRENCY: str = "CAD"

    @field_validator('NOTIONAL_AMT')
    @classmethod
    def validate_notional(cls, v):
        if v < 0:
            raise ValueError("Regulatory block: Negative Notional detected.")
        return v