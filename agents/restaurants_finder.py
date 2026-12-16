# KROK 2 - Ograniczenie ilości tooli modelu
# from deepagents import FilesystemMiddleware
# KROK 2 - KONIEC
from consts import BACKUP_MODEL, CACHE_TTL_SECONDS
from observability.langfuse_client import langfuse_client
from tools.find_restaurants import find_restaurants

def get_restaurants_finder_subagent() -> dict[str, str]:
    prompt = langfuse_client.get_prompt(
        "restaurants_finder/system_prompt",
        cache_ttl_seconds=CACHE_TTL_SECONDS
    )

    return {
        "name": "restaurants_finder_agent",
        "description": f"Wyszukuje restauracje w danym miescie, w zaleznosci od podanego przedzialu cenowego i rodzaju kuchni",
        "system_prompt": prompt.compile(),
        "model": prompt.config.get("model", BACKUP_MODEL),
        "tools": [find_restaurants],
        # KROK 2 - Ograniczenie ilości tooli modelu
        # "middleware": [FilesystemMiddleware(tools=['read_file'])]
        # KROK 2 - KONIEC
    }
