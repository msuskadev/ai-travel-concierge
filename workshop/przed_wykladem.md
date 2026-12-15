# Workshop: Observability i monitoring aplikacji LLM - PRZYGOTOWANIE

## 1. Pobranie repozytorium

Pobierz repozytorium [ai-travel-concierge](https://github.com/msuskadev/ai-travel-concierge) i przełącz się na branch `wyklad-04`.

**Jeżeli repozytorium zostało już wcześniej pobrane:**

```bash
git fetch
git switch wyklad-04
```

**Jeżeli pobierasz repozytorium po raz pierwszy:**

```bash
git clone https://github.com/msuskadev/ai-travel-concierge.git
cd ai-travel-concierge
git switch wyklad-04
```

## 2. Instalacja wymaganych bibliotek

W katalogu głównym projektu uruchom:

```bash
uv sync
```

Polecenie zainstaluje wszystkie wymagane zależności projektu.

## 3. Uruchomienie Langfuse

Uruchom Langfuse, a następnie otwórz odpowiednią organizację i projekt.

Szczegółowe informacje dotyczące konfiguracji i uruchomienia Langfuse znajdują się w materiałach do **Wykładu 03**.

## 4. Import promptów do Langfuse

Przejdź do sekcji **Prompts**.

1. Jeżeli w projekcie znajdują się już jakieś prompty, usuń je.
2. Zaimportuj przygotowany zestaw promptów:
   - Wybierz opcję **Import** w sekcji Prompts.
   - Wskaż plik `workshop/PROMPTS_TO_IMPORT.json` znajdujący się w repozytorium.
   - Zatwierdź import, klikając **Import**.

Po poprawnym zaimportowaniu powinny pojawić się cztery foldery:

- `travel_planner`
- `restaurants_finder`
- `general`
- `city_insight`

W każdym folderze znajduje się prompt systemowy wykorzystywany przez odpowiedniego agenta.

**Ważne – konfiguracja modeli**
```
Wszystkie zaimportowane prompty mają domyślnie przypisany model `google_genai:gemini-3.5-flash-lite`.

Jeżeli chcesz skorzystać z innego modelu, możesz zmienić jego konfigurację:
  - bezpośrednio w Langfuse, edytując odpowiedni prompt i jego sekcję **Config**;
  - przed importem, modyfikując konfigurację modelu w pliku `PROMPTS_TO_IMPORT.json`.

Jeżeli zmieniasz konfigurację w pliku JSON, zaimportuj prompty ponownie.
```

## 5. Oznaczenie wersji produkcyjnych

Dla każdego promptu oznacz jego najnowszą wersję etykietą (label) `production`.

Dzięki temu aplikacja będzie mogła pobierać aktualnie obowiązujące wersje promptów z Langfuse.

## 6. Konfiguracja połączenia z Langfuse

Zweryfikuj, czy plik `.env` zawiera poprawne zmienne środowiskowe niezbędne do komunikacji aplikacji z Langfuse.

Klucze API znajdziesz w Langfuse w sekcji:

**Project Settings → API Keys**

Jeżeli nie masz jeszcze wygenerowanych kluczy, utwórz nowe (instrukcja znajduje się w materiałach do Wykładu 03) i skopiuj je do pliku `.env`.

Wymagana konfiguracja:

```env
LANGFUSE_SECRET_KEY="sk-lf-..."
LANGFUSE_PUBLIC_KEY="pk-lf-..."
LANGFUSE_BASE_URL="http://localhost:3000"
```

## 7. Uruchomienie aplikacji

W katalogu głównym projektu uruchom aplikację:

```bash
streamlit run main.py
```

## 8. Testowanie aplikacji

Przetestuj działanie aplikacji, korzystając z dowolnego zapytania dotyczącego planowania podróży.

**Przykładowe zapytanie:**

```
Zaplanuj mi weekend w Gdańsku. Jadę z dziewczyną, budżet na osobę to 200 zł dziennie.
```

**Oczekiwany rezultat:**

Poprawnie działająca aplikacja powinna wygenerować odpowiedź zawierającą:

- krótką charakterystykę wskazanego miasta i kilka ciekawostek;
- propozycję planu zwiedzania;
- listę 5 rekomendowanych restauracji.

