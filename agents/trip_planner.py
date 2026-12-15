from datetime import date

from deepagents import create_deep_agent
from langfuse import observe, propagate_attributes

from agents.city_insight import get_city_insight_subagent
from agents.restaurants_finder import get_restaurants_finder_subagent
from consts import BACKUP_MODEL, FALLBACK_PROMPT, CACHE_TTL_SECONDS
from tools.get_exchange_rate import get_exchange_rate
from observability.langfuse_client import langfuse_client

# KROK 1 - Włączenie Observability w Langfuse
# from observability.langfuse_client import langfuse_handler



# Usuwanie nadmiarowych tooli wysyłanych do modelu, które nie są potrzebne w tym kontekście
# from deepagents.middleware.filesystem import FilesystemMiddleware


def create_trip_planner_agent():
    prompt = langfuse_client.get_prompt("travel_planner/system_prompt", 
                cache_ttl_seconds=CACHE_TTL_SECONDS,
                fallback=FALLBACK_PROMPT)

    config = prompt.config
    model = config.get("model", BACKUP_MODEL)

    return create_deep_agent(
        name="trip_planner_agent",
        model=model,
        system_prompt=prompt.compile(footer_year=date.today().year),
        subagents=[get_city_insight_subagent(), get_restaurants_finder_subagent()],
        #middleware=[FilesystemMiddleware(tools=['read_file'])],
        tools=[get_exchange_rate]
    )

#@observe()
def stream_trip_planner(messages,):
    """Stream planner events for a conversation."""

    # with propagate_attributes(
    #     tags=["v.1.0.0"]
    # ):
    return create_trip_planner_agent().stream(
        {"messages": messages},
        stream_mode=["messages", "values"],
        subgraphs=True,
        version="v1",
        # KROK 1 - Włączenie Observability w Langfuse
        # config={"callbacks": [langfuse_handler]},
        # KROK 1 - KONIEC
    )
