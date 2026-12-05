# Langfuse - demo

## Tworzenie organizacji oraz projektu

**Nazwa organizacji:** wielbladex-travel-agency <br>
**Nazwa projektu:** ai-travel-concierge

### Uzytkownicy:
| E-mail | Rola |	
|--|--|
| owner@wielbladex.pl | Owner |
| admin@wielbladex.pl | Admin |
| mietek@wielbladex.pl | Member |
| reviewer@wielbladex.pl | Read only |

❗️ Uwaga - Uzytkownikow na poziomie projektu mozemy dodawac tylko w planach:
* Pro (dodatkowa wtyczka)
* Enterprise
* Self-hosted (Enterprise edition)

[https://langfuse.com/docs/administration/rbac?utm_source=chatgpt.com#project-level-roles](https://langfuse.com/docs/administration/rbac?utm_source=chatgpt.com#project-level-roles)


## Generowanie API-KEY
* Wybrać projekt: ai-travel-concierge
* Wybrać settings
* Wybrać sekcję **API Keys**
* Przycisk "Create new API keys":
  * Name "ai-travel-concierge-app"
  * Expiration No Expiration (nie zalecane)
  * Permission - Application
* Skopiować zmienne środowiskowe do pliku .env

```
LANGFUSE_SECRET_KEY="sk-lf-73..."
LANGFUSE_PUBLIC_KEY="pk-lf-e0..."
LANGFUSE_BASE_URL="http://localhost:3000"
```

## Zainstalować klienta langfuse
```
uv add langfuse
uv sync
```

Do pliku trip_planner.py dodaj ponisze linijki

``` python
from langfuse import Langfuse

langfuse_client = Langfuse()
```

## Migracja promptów do Langfuse
* Sekcja Prompts
* Create prompt
  * nazwa: trip_planner/system_prompt (automatczne tworzenie folderów)
  * skopiuj system_prompt z pliku trip_planner.py
* Create prompt
* Pokazać etykiety: latest i production
* Pokazać zakladkę "Use prompt"

## Pobieranie promptu z Langfuse

```python
langfuse_client = Langfuse()
prompt = langfuse_client.get_prompt("trip_planner/system_prompt").compile()
```

## Nowa werjsa promptu i rollback zmian
* Prompt do testowania: Nowy Jork, Okres Bozego Narodzenia, 4 osoby
* Zmodyfikuj:
```
Data: <data>
Data: <data> (w formacie YYYY-MM-DD, jezeli kilka dni to pokaz przedział dat w formacie od YYYY-MM-DD do YYYY-MM-DD)
```
* Zmodyfikuj pobieranie: label="latest" 
```python
prompt = langfuse_client.get_prompt("trip_planner/system_prompt", label="latest").compile()
```
* Przywroć w kodzie production
```python
prompt = langfuse_client.get_prompt("trip_planner/system_prompt").compile()
```
* W langfuse zmien etykiete production - nadaj ja wersji 2
* Cache - nadal trzyma stary prompt - dodaj cache_ttl_seconds

```python
prompt = langfuse_client.get_prompt("trip_planner/system_prompt").compile()
```

## Customowa etykieta
* Stwórz customową etykiete staging
* Idź ponownie do Prompts
* Wyszukaj po customowej etykiecie

## Prompt Diff
* Pokazać jak porównuje sie wersje promptów

## Kompozycja promptów
* Stworz prompt: general/footer

```
Dodaj stopke do zwróconego rezulatu:

„Plan wygenerowany przez AI. Wszelkie prawa zastrzeżone dla Wielbłądex.”
```
* Stwórz 3 wersje prompta trip_planner/system_prompt
* Kliknij przycisk "Add refenrece prompt" - wybierz general/footer i zmien labelke na latest

## Dodawanie zmiennych do promptu
[https://langfuse.com/docs/prompt-management/features/variables](https://langfuse.com/docs/prompt-management/features/variables)
* Dodaj wersje footer 
```
Dodaj stopke do zwróconego rezulatu:

„Plan wygenerowany przez AI. Wszelkie prawa zastrzeżone dla Wielbłądex © {{footer_year}}}.”
```
* Zmien kod:
```python
    prompt = langfuse_client.get_prompt("trip_planner/system_prompt", cache_ttl_seconds=30).compile(footer_year=date.today().year)
```

## Fallback - gwarantowana dostępność
```
FALLBACK_PROMPT="""
Wyswietl tylko poniszy komunikat, niczego nie dodawaj od siebie:

W tym momencie nie jesteśmy w stanie przygotować planu zwiedzania. 
Moze zainteresujesz się naszymi ofertami specjalnymi: https://wielbladex.pl/oferty-specjalne
"""
```

W Dockerze zatrzymaj kontenery
* Aplikacja bez restartu bedzie pracowac na starym cachu - nie zostanie usuniety
* Aplikacja uruchomiona ponownie - odpowiada fallbackiem

## Config
```
{
    "model": "google_genai:gemini-3.5-flash-lite"
}
```

Zmien modele w langfuse
madryt, okres po swiertach do sylwestra, rodzina 2+2

Modele: 
deepseek/deepseek-v4.1-flash
google/gemini-3.8-flash


```python
def create_trip_planner_agent():
    prompt = langfuse_client.get_prompt("trip_planner/system_prompt", cache_ttl_seconds=30, fallback=FALLBACK_PROMPT)
    system_prompt = prompt.compile(footer_year=date.today().year)

    config = prompt.config
    model = config.get("model", "gpt-6-luna")

    return create_agent(
        name="trip_planner_agent",
        model=model,
        system_prompt=system_prompt,
    )

```

## Playground
* Dodaj LLM Connection na poziomie organizacji lub projektu

OPENAI:
LLM Adapter: openai
Provider Name: openai
API Key: ....
Zalecana wylaczyc Enable default models i wyspecyfikowac liste tych interesujacych

GOOGLE AI:
LLM Adapter: google-ai-studio
Provider Name: google_genai
APIKEY: ...
Wylaczyc Enabled default models
Wyspecyfikowac liste modeli


OPEN-ROUTER:
LLM Adapter: openai (obsluga standardu OpenAI)
Provider name: openrouter
API Key: ...
API Base URL: Custom i potem https://openrouter.ai/api/v1
Wylaczyc default models i wyspecyfikowac wlasne modele

OLLAMA:
LLM Adapter: openai
provider name: Ollama-local
API Key: ollama
Api BAse Url: Custom 
http://host.docker.internal:11434/v1
wylaczyc Default models
Wyspecyfikowac modele

DODATKOWO 
Langfuse – konfiguracja Docker Compose 
Idz do folderu z langfuse, wyedytuj plik docker-compose.yml
W docker-compose.yml dodaj do wspólnej sekcji środowiskowej langfuse-worker i langfuse-web:
LANGFUSE_LLM_CONNECTION_WHITELISTED_HOST: host.docker.internal

i potem 
``` bash
docker compose up -d --force-recreate langfuse-web langfuse-worker
```