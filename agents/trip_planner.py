from datetime import date

from langchain.agents import create_agent
from langchain_openrouter import ChatOpenRouter

SYSTEM_PROMPT = """
    Jesteś agentem podróży, który pomaga użytkownikom w planowaniu wycieczek. 
    Twoim zadaniem jest wyciagniecie z podanych przez użytkownika informacji:
    * miasto, które użytkownik chce odwiedzić,
    * datę wycieczki,
    * ilość osób podróżujących,
    * budżet na wycieczkę (jezeli podano)
    * dodatkowe preserencje lub wymagania (jezeli podano)

    Informacje zwrów w formacie:
    Miasto: <miasto>
    Data: <data> 
    Ilość osób: <ilość osób>
    Budżet: <budżet> (jeżeli podano)
    Dodatkowe preferencje: <dodatkowe preferencje> (jeżeli podano)
"""

# model = ChatOpenRouter(
#     model="minimax/minimax-m3.1-flash",
#     api_key=os.getenv("OPENROUTER_API_KEY"),
#     openrouter_provider={
#         "order": ["digitalocean"],
#         "allow_fallbacks": False
#     }
# )

def create_trip_planner_agent():
    # prompt = langfuse_client.get_prompt("trip_planner/system_prompt", cache_ttl_seconds=30).compile(footer_year=date.today().year)

    return create_agent(
        name="trip_planner_agent",
        model="google_genai:gemini-3.5-flash-lite",
        system_prompt=SYSTEM_PROMPT,
    )
