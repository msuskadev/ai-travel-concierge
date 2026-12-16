from datetime import date

from deepagents import create_deep_agent

from agents.city_insight import get_city_insight_subagent
from agents.restaurants_finder import get_restaurants_finder_subagent
from consts import BACKUP_MODEL, FALLBACK_PROMPT, CACHE_TTL_SECONDS
from tools.get_exchange_rate import get_exchange_rate
from observability.langfuse_client import langfuse_client

# KROK 1 - Włączenie Observability w Langfuse
# from observability.langfuse_client import langfuse_handler
# KROK 1 - KONIEC

# KROK 2 - Ograniczenie ilości tooli modelu
# from deepagents import FilesystemMiddleware
# KROK 2 - KONIEC

# KROK 4 - Tagi
# from langfuse import observe, propagate_attributes
# KROK 4 - KONIEC

# KROK 11 - Powiazanie promptu z traces
# @observe(as_type="generation", name="initialize_trip_planner_agent")
# KROK 11 - KONIEC
def create_trip_planner_agent():
    prompt = langfuse_client.get_prompt("travel_planner/system_prompt", 
                cache_ttl_seconds=CACHE_TTL_SECONDS,
                fallback=FALLBACK_PROMPT)

    config = prompt.config
    model = config.get("model", BACKUP_MODEL)

    # KROK 11 - Powiazanie promptu z traces
    # langfuse_client.update_current_generation(
    #         prompt=prompt
    #     )
    # KROK 11 - KONIEC

    return create_deep_agent(
        name="trip_planner_agent",
        model=model,
        system_prompt=prompt.compile(footer_year=date.today().year),
        subagents=[get_city_insight_subagent(), get_restaurants_finder_subagent()],
        tools=[get_exchange_rate],
        # KROK 2 - Ograniczenie ilości tooli modelu
        # middleware=[FilesystemMiddleware(tools=['read_file'])],
        # KROK 2 - KONIEC
    )

# KROK 4 - Tagi
# @observe()
# KROK 4 - KONIEC
def stream_trip_planner(messages,):
    """Stream planner events for a conversation."""

    # KROK 4 - Tagi
    # with propagate_attributes(
    #     tags=["v.1.0.0"]
    # ):
    # KROK 4 - KONIEC
    return create_trip_planner_agent().stream(
        {"messages": messages},
        stream_mode=["messages", "values"],
        subgraphs=True,
        version="v1",
        # KROK 1 - Włączenie Observability w Langfuse
        # config={"callbacks": [langfuse_handler]},
        # KROK 1 - KONIEC
    )
