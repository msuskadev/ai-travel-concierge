# Observability i monitoring aplikacji LLM - WORKSHOP

## Włączenie Observability w Langfuse

1. Idź do sekcji Tracing
2. Kliknij przycisk **Create new API Key**
3. Skopiuj zmienne środowiskowe do pliku .env:

``` bash
LANGFUSE_SECRET_KEY="sk-lf-dc2c••••••••••••••••••••4068"
LANGFUSE_PUBLIC_KEY="pk-lf-9977••••••••••••••••••••406844"
LANGFUSE_BASE_URL="http://localhost:3000"
```
4. Idź do pliku *observability/langfuse_client.py* odkomentuj sekcję oznaczoną jako KROK 1
5. Przejdź do pliku **agents/trip_planner.py** odkomentuj sekcję oznaczoną jako KROK 1
6. Uruchom aplikacje:

``` bash
streamlit run main.py
```

7. Po wpisaniu dowolnego promptu w sekcji traces powinien pojawić się pierwszy trace


1. Analiza działania Agenta

Przykładowy prompt:
> zaplanuj mi wycieczkę do Londynu, na 5 dni, od 26.grudnia, Rodzina 2+2, dzienny budżet 150 GBP dziennie

- oczekiwanie: tool exchange_rate nie bedzie wywołany
- Plan przygotowany poprawnie
- restauracje znalezione i posortowane wg ilosci gwiazdek

Widzimy, ze modele maja włączone następujące toole:
1.ls
2.read_file
3.write_file
4.edit_file
5.delete
6.glob
7.grep
8.task
9.get_exchange_rate

mozemy je wyłączyć w kazdym agencie poprzez:

``` python
from deepagents.middleware.filesystem import FilesystemMiddleware

agent = create_deep_agent(
    ...,
    middleware=[FilesystemMiddleware(tools=['read_file'])],
)
```

UWAGA: READ_FILE jest obowiązkowe


2. Środowiska:

* Do pliku .env dodaj następującą zmienną środowiskową:

```
LANGFUSE_TRACING_ENVIRONMENT=NAZWA_SRODOWISKA
```

* Uruchom ponownie aplikacje, wywołaj prompt, np:

> nowy jork, okres swiat bozego narodzenia, singiel, 100 USD dziennie

* Sprawdz w wyszukiwarce zapytanie:
> environment:staging name:=trip_planner_agent 

Środowiska pozwalają rozróznic srodowisko na ktorym dany prompt byl wykonany, dodatkowo pozbierac datasety wg srodowisk

Środowiska muszą być ciagani znaków spełniajacych REGEX: ^(?!langfuse)[a-z0-9-_]+$ with at most 40 characters.
* nie moga zaczynać się od langfuse i musza zawierac tylko male litery, numery, myslniki i podlreslenia
* Zapisanie np. PRODUCTION zostane zamienione na production

3. Tagi

* metode oznaczyc atrybutem: @observe()
i potem:
```
    with propagate_attributes(
        tags=["v.1.0.0"]
    ):
      ...
```

* tagi wyszukujemy: traceTags: v.1.0.0


4. Komentarze:

* do kadego elementu mozemy dodac komentarze
i potem wyszukiwac je poprzez:

commentContent:*@owner* 
albo hasCommentContent

5. Log levels

``` python
if len(matches) == 0:
        langfuse_client = get_client()
        langfuse_client.update_current_span(
            level="WARNING",
            name="find_restaurants_no_results",
            status_message=f"No restaurants found for city={city}, price_range={price_range}, cuisine={cuisine}"
        )
```

6. Search bar and full search text

7. Masking 

Kod w masking.py

> przygotuj mi plan zwiedzania WArszawy, 13-18 stycznia, rodzina 2+2, plan wyslij mi na adres email tomek@gmail.com, smsem na numer telefonu 508 134 552, ewentualne reserwacje zaplac moja karta 4566 0000 2234 8453

8. Data retention
Project settings ()na poziomie projektu) -> data retention
w self hosted 
LANGFUSE_INIT_PROJECT_RETENTION=3 # minimalna wartosc
self hosted tylko dla Enterprise Edition
cloud od PRO

9. Sampling
LANGFUSE_SAMPLE_RATE=0.5 # 50% logow 

10. Link to prompts
@observe(as_type="generation", name="initialize_trip_planner_agent")
...
i w metodzie:
``` python
 langfuse_client.update_current_generation(
            prompt=prompt,
            model=model,
        )
```

11. Custom dashboard

12. alerts

13. custom finder

###############
## features:



* topics:
https://langfuse.com/docs/observability/features/topics
Maybe to show?

* alerts - notify via discord







* custom dashboard



* charts - p95, p99 its