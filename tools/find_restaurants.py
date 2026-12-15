import csv
import random
from pathlib import Path

from langchain.tools import tool
from langfuse import get_client, observe

_RESTAURANTS_FILE = Path(__file__).resolve().parents[1] / "db" / "restaurants" / "restaurants.csv"


@tool
#@observe(as_type="retriever", name="find_restaurants")
def find_restaurants(
    city: str, price_range: float, cuisine: str | None = None
) -> list[dict[str, str | float | int]]:
    """Znajdź restauracje, których średnia cena posiłku nie przekracza limitu w wybranej walucie.

    Parametr cuisine jest opcjonalny; użyj wartości "any", aby pominąć ten filtr.
    Zwraca maksymalnie pięć losowo wybranych wyników, posortowanych malejąco
    według oceny Google.
    """
    with _RESTAURANTS_FILE.open(encoding="utf-8-sig", newline="") as file:
        restaurants = list(csv.DictReader(file))

    matches = [
        {
            "name": row["Restaurant Name"],
            "average_meal_price": row["Average Meal Price"],
            "city": row["City"],
            "cuisine": row["Cuisine Type"],
            "google_rating": float(row["Google Rating"]),
            "google_reviews": int(row["Google Reviews"]),
        }
        for row in restaurants
        if row["City"].casefold() == city.strip().casefold()
        and float(row["Average Meal Price"].split()[0]) <= price_range
        and (
            cuisine is None
            or cuisine.strip().casefold() == "any"
            or row["Cuisine Type"].casefold() == cuisine.strip().casefold()
        )
    ]

    # if len(matches) == 0:
    #     langfuse_client = get_client()
    #     langfuse_client.update_current_span(
    #         level="WARNING",
    #         name="find_restaurants_no_results",
    #         status_message=f"No restaurants found for city={city}, price_range={price_range}, cuisine={cuisine}"
    #     )

    return sorted(random.sample(matches, min(5, len(matches))), key=lambda item: item["google_rating"], reverse=True)
