import json
import math
import re
import time
from pathlib import Path

import requests
from models.exchange_rate import ExchangeRateResult
from langchain.tools import tool

# KROK 5 - Dodatkowe, własne obserwacje w Langfuse
# from langfuse import observe
# KROK 5 - KONIEC

_CACHE_TTL_SECONDS = 24 * 60 * 60
_DATA_DIR = Path(__file__).resolve().parents[1] / "db" / "exchange_rates"
_API_URL = "https://open.er-api.com/v6/latest"
_CURRENCY_CODE = re.compile(r"^[A-Z]{3}$")

# KROK 5 - Dodatkowe, własne obserwacje w Langfuse
# @observe(as_type="retriever", name="Calling Open ER API for exchange rates")
# KROK 5 - KONIEC
def _get_rates(base_currency: str) -> dict[str, float]:
    """Return rates for a base currency, using a 24-hour file cache."""
    _DATA_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = _DATA_DIR / f"exchange_rates_{base_currency}.json"
    now = time.time()

    try:
        cached = json.loads(cache_path.read_text(encoding="utf-8"))
        rates = cached["rates"]
        age = now - cached["cached_at"]
        if cached["base"] == base_currency and 0 <= age < _CACHE_TTL_SECONDS and isinstance(rates, dict):
            return rates
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
        pass

    response = requests.get(f"{_API_URL}/{base_currency}", timeout=10)
    response.raise_for_status()
    payload = response.json()

    if payload.get("result") != "success" or payload.get("base_code") != base_currency:
        raise RuntimeError(f"Exchange-rate API returned an invalid response: {payload}")

    rates = payload.get("rates")
    if not isinstance(rates, dict):
        raise RuntimeError("Exchange-rate API response did not contain rates")

    cache_path.write_text(
        json.dumps({"cached_at": now, "base": base_currency, "rates": rates}, indent=2),
        encoding="utf-8",
    )
    return rates

@tool
def get_exchange_rate(currency_from: str, currency_to: str, amount: float = 1.0) -> ExchangeRateResult:
    """Przelicza kwotę na podstawie kursów Open ER API i zapisuje do lokalnego cache'u ważnego 24 godziny.
    Jeśli cache istnieje i jest aktualny, używa go zamiast wywoływać API.
    Jeśli API nie udostępnia kursu dla waluty docelowej, użyj USD.
    """
    currency_from, currency_to = currency_from.strip().upper(), currency_to.strip().upper()
    if not _CURRENCY_CODE.fullmatch(currency_from) or not _CURRENCY_CODE.fullmatch(currency_to):
        raise ValueError("Currency codes must be three letters, such as EUR or PLN")
    if not math.isfinite(amount):
        raise ValueError("Amount must be a finite number")

    rates = _get_rates(currency_from)
    if currency_to not in rates and "USD" in rates:
        currency_to = "USD"
    try:
        rate = float(rates[currency_to])
    except KeyError as exc:
        raise ValueError(f"Unsupported target currency: {currency_to}") from exc

    return {
        "amount": amount * rate,
        "rate": rate,
        "currency": currency_to,
    }

