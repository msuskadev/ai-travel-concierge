# KROK 2 - Ograniczenie ilości tooli modelu
# from deepagents import FilesystemMiddleware
# KROK 2 - KONIEC
from consts import BACKUP_MODEL, CACHE_TTL_SECONDS
from observability.langfuse_client import langfuse_client

def get_city_insight_subagent() -> dict[str, str]:
    prompt = langfuse_client.get_prompt(
        "city_insight/system_prompt",
        cache_ttl_seconds=CACHE_TTL_SECONDS
    )

    return {
        "name": "city_insight_agent",
        "description": f"Generuje krótką charakterystykę miasta",
        "system_prompt": prompt.compile(),
        "model": prompt.config.get("model", BACKUP_MODEL),
        # KROK 2 - Ograniczenie ilości tooli modelu
        # "middleware": [FilesystemMiddleware(tools=['read_file'])]
        # KROK 2 - KONIEC
    }
