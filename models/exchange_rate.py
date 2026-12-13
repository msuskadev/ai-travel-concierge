from typing import TypedDict

class ExchangeRateResult(TypedDict):
    amount: float
    rate: float
    currency: str
