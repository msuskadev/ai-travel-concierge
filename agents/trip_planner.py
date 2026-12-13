from datetime import date

from deepagents import create_deep_agent

from langfuse import Langfuse

from agents.city_insight import get_city_insight_subagent
from agents.restaurants_finder import get_restaurants_finder_subagent
from consts import BACKUP_MODEL, FALLBACK_PROMPT, CACHE_TTL_SECONDS
from tools.get_exchange_rate import get_exchange_rate

langfuse_client = Langfuse()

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
        tools=[get_exchange_rate],    
    )
