# Observability i monitoring aplikacji LLM - WORKSHOP

## KROK 1 - Włączenie Observability w Langfuse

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

```
Zaplanuj mi Sylwester i Nowy Rok w Nowym Jorku, singiel, budzet 500 $ dziennie
```

## KROK 2 - Ograniczenie ilości tooli modelu

1. Otwórz Observation typu Generation, np. ChatGoogleGenerativeAI

2. Rozwiń sekcję Tools

3. Po prawej stronie są zakładki "Called / Not Called"

4. Kliknij na **Not called**

5. Powinna pojawić się lista następujących tooli:

``` bash
1.ls
2.read_file
3.write_file
4.edit_file
5.delete
6.glob
7.grep
8.task
9.get_exchange_rate
```

6. Żeby oszczędzić ilość tokenów (kazdy tool ma swój opis), mozemy je wyłączyc

7. W kazdym agencie importujemy klasę:

``` python
from deepagents import FilesystemMiddleware
```
8. Następnie dodajemy middleware:

``` python
agent = create_deep_agent(
    ...,
    middleware=[FilesystemMiddleware(tools=['read_file'])],
)
```

9. Ponownie uruchamiamy aplikację z tym samym promptem co wcześniej - pozwoli to na porównanie ilości zuzytych tokenow

```
Zaplanuj mi Sylwester i Nowy Rok w Nowym Jorku, singiel, budzet 500 $ dziennie
```

10. Nowy trace i Generation powinny mieć tylko niezbędne toole, ilość tokenów zmniejszona

## KROK 3 - Środowiska

1. Do pliku .env dodaj następującą zmienną środowiskową:

``` bash
LANGFUSE_TRACING_ENVIRONMENT=NAZWA_SRODOWISKA 
# gdzie NAZWA_SRODOWISKA to np. staging
```
2. Uruchom ponownie aplikacje, wywołaj prompt, np:

```
Wrocław, Majówka 2027, rodzina 2+2, 100 PLN na osobę dziennie
```

4. Sprawdz w wyszukiwarce zapytanie:
```
environment:staging name:=trip_planner_agent 
```

Środowiska pozwalają rozróznic srodowisko na ktorym dany prompt byl wykonany, dodatkowo pozbierac datasety wg srodowisk

Środowiska muszą być ciagani znaków spełniajacych REGEX: ^(?!langfuse)[a-z0-9-_]+$ with at most 40 characters.
* nie moga zaczynać się od langfuse i musza zawierac tylko male litery, numery, myslniki i podlreslenia
* Zapisanie np. PRODUCTION zostane zamienione na production

## KROK 4 - Tagi

1. Importujemy następujące klasy:

``` python
from langfuse import observe, propagate_attributes
```

2. Metodę, którą chcemy otagować, oznaczamy atrybutem:

``` python
@observe()
```

3. I w miejscu, które chcemy, zeby w logach miało tag dodajemt ponizsze linjki kodu:
``` python
    with propagate_attributes(
        tags=["v.1.0.0"]
    ):
      ...
```
4. Uruchamiamy aplikację i wykonujemy prompt
5. Sprawdzamy w aplikacji czy logi są odpowiednio otagowane i czy mozna wyszukać po tagu
```
traceTags:v.1.0.0 
```

## KROK 5 - Dodatkowe, własne obserwacje w Langfuse
1. Idź do pliku **tools/get_exchange_rate.py**

2. Zaimportuj klasę
``` python
from langfuse import observe
```

3. Oznacz metodę **_get_rates(base_currency: str) -> dict[str, float]**

```
@observe(as_type="retriever", name="Calling Open ER API for exchange rates")
```

4. Uruchom ponownie aplikacje i wykonaj prompt, który wywoła narzędzie exchange_rates

```
Zaplanuj mi weekend w Tokio, dla dwóch osób, budzet to 150 EUR dziennie na osobe
```

5. W Trace wyszukaj wywołanie metody _get_rates...

## KROK 6 - Komentarze

1. Do kadego elementu mozemy dodac komentarze i potem wyszukiwac je poprzez:

```
commentContent:*@owner* 
albo hasCommentContent
```

## KROK 7 - poziomy logowania

1. Idz do pliku **tools/find_restaurants.py**
2. Odkomentuj kod 
3. Uruchom uzywajac np. ponizszego promptu:
```
Zaplanuj mi romantyczny weekend w Dzierzoniowie, dwie osoby, budzet 70 zł 
```

## KROK 8 - maskownaie danych

1. Idz do pliku **observability/langfuse_client.py**
2. Odkomentuj kod oznaczony **KROK 8**, zakomentuj wszystkie pozostale inicjalizacje langfuse
3. Uruchom uzywajac np. ponizszego prompty
```
przygotuj mi plan zwiedzania Gdańska, 13-15 stycznia, rodzina 2+2, plan wyslij mi na adres email tomek@gmail.com, smsem na numer telefonu 508 134 552, ewentualne rezerwacje zaplac moja karta 4566 0000 2234 8453, budzet 200 PLN na osobe
```

## KROK 9 - Retencja danych
1. Idz do pliku .env
2. Odkomentuj linkjke oznaczona **KROK 9**
3. 
``` python
LANGFUSE_INIT_PROJECT_RETENTION=3 # minimalna wartosc
# self hosted tylko dla Enterprise Edition
# cloud od PRO
```

## KROK 10 - Sampling

1. Idz do pliku .env
2. Odkomentuj linkjke oznaczona **KROK 10**
3. 
``` python
LANGFUSE_SAMPLE_RATE=0.5  # 50% logow 
```

## KROK 11 - Powiazanie promptow z trace
1. Zakomentuj linjke z kroku 10, zeby logowane byly wszystkie traces
2. Idz do pliku **agents/trip_planner.py**
3. Odkomentuj kod oznaczony **KROK 11**
4. Uruchom ponownie aplikacje
5. Wpisz prompt, np. 

```
Weekend w Monachium, dwie osoby, budzet 200 EUR dziennie
```
6. Powinien sie pojawic nowy trace, a w nim observacja: initialize_trip_planner_agent
7. Obserwacja zawiera dodatkowa informacje o prompcie i jego wersji
8. Wyszukaj prompt w quick searchu: 
```
promptName:...
```

## KROK 12 - Customowy dashboard
1. Idz w langfuse do sekcji Dashboard
2. Kliknij przycisk New dashboard
3. Nadaj nazwe i następnie kliknij przycisk Add widget
4. Itd.

## KROK 13 - Wykresy
1. Otwórz sekcję Tracing
2. Zmian widok z Table to Charts
3. Wybierz typ wykresu, metryke (np. latency), typ agregacji

# KROK 14 - Alerty (Dla zaawansowanych)
Szczególowa instrukcja znajduje się w pliku - alerty.md
