# Integracja Langfuse z GitHub Actions i Discord – automatyczne powiadomienia

## Cel

Celem ćwiczenia jest skonfigurowanie mechanizmu automatycznego powiadamiania zespołu o problemach wykrywanych przez Langfuse.

Wykorzystamy:
- **Langfuse** – monitorowanie aplikacji LLM i generowanie alertów.
- **GitHub Actions** – automatyczne uruchamianie workflow po otrzymaniu zdarzenia.
- **Discord** – kanał komunikacyjny, na którym będą publikowane powiadomienia.

Przykładowy scenariusz: jeżeli jakość odpowiedzi agenta spadnie poniżej określonego progu, Langfuse wygeneruje alert, GitHub Actions uruchomi workflow, a zespół otrzyma powiadomienie na Discordzie.

## 1. Przygotowanie Discord Webhook

Webhook umożliwia wysyłanie wiadomości na określony kanał Discord bez konieczności tworzenia bota.

1. Otwórz swój serwer Discord.
2. Wybierz kanał, na którym mają pojawiać się powiadomienia, np. `#llm-alerts`.
3. Przejdź do **Edit Channel → Integrations**.
4. Wybierz **Create Webhook**.
5. Nadaj webhookowi nazwę, np. `Langfuse Monitor`.
6. Skopiuj wygenerowany Webhook URL.

Przykładowy adres:

```text
https://discord.com/api/webhooks/WEBHOOK_ID/WEBHOOK_TOKEN
```

**Uwaga:** cały adres Webhook URL jest sekretem. Każda osoba, która go posiada, może publikować wiadomości na wskazanym kanale. Nie należy umieszczać go bezpośrednio w kodzie aplikacji ani repozytorium.

## 2. Konfiguracja GitHub Actions

GitHub Actions pozwala automatycznie uruchamiać workflow na podstawie zdarzeń zewnętrznych. W tym ćwiczeniu wykorzystamy mechanizm `workflow_dispatch`.

### 2.1. Utworzenie GitHub Personal Access Token

1. Otwórz GitHub → Settings → Developer settings → Personal access tokens.
2. Wybierz **Fine-grained tokens**.
3. Wygeneruj nowy token.
4. Ogranicz jego dostęp do repozytorium wykorzystywanego w ćwiczeniu.
5. Nadaj uprawnienie **Contents: Read and write**.
6. Zapisz wygenerowany token – będzie potrzebny podczas konfiguracji Langfuse.

Token będzie wykorzystywany przez Langfuse do uruchamiania workflow w GitHub Actions.

### 2.2. Dodanie Discord Webhook URL do GitHub Secrets

W repozytorium GitHub:

1. Przejdź do Settings → Secrets and variables → Actions.
2. Wybierz **New repository secret**.
3. Ustaw nazwę:

```text
DISCORD_WEBHOOK_URL
```

4. W polu Secret wklej wcześniej wygenerowany Discord Webhook URL.
5. Zapisz konfigurację.

Dzięki temu workflow będzie mógł korzystać z adresu webhooka bez umieszczania go bezpośrednio w kodzie.

### 2.3. Utworzenie GitHub Actions Workflow

W repozytorium utwórz plik:

```text
.github/workflows/langfuse-alert.yml
```

Dodaj następującą definicję:

```yaml
name: Langfuse alert to Discord

on:
  repository_dispatch:
    types: [langfuse-alert]

jobs:
  notify:
    runs-on: ubuntu-latest
    steps:
      - name: Post to Discord
        env:
          DISCORD_WEBHOOK_URL: ${{ secrets.DISCORD_WEBHOOK_URL }}
          PAYLOAD: ${{ toJson(github.event.client_payload) }}
        run: |
          # Accept either {payload: {...}} or the bare alert object
          echo "$PAYLOAD" | jq '(.payload // .) as $p | {
            embeds: [{
              title: ($p.message.title // "Langfuse alert")[0:256],
              description: ($p.message.body // "See Langfuse for details")[0:4000],
              url: $p.permalink,
              color: (
                if $p.severity == "ALERT" then 15158332
                elif $p.severity == "WARNING" then 15105570
                else 9807270 end
              ),
              fields: [
                {name: "Severity", value: ($p.severity // "n/a"), inline: true},
                {name: "Window", value: ($p.window // "n/a"), inline: true},
                {name: "Metric value", value: (($p.metricValue // "n/a") | tostring), inline: true}
              ],
              timestamp: $p.timestamp
            }]
          }' | curl -sS -f -H "Content-Type: application/json" -d @- "$DISCORD_WEBHOOK_URL"
```

Workflow:
- Odbiera parametry alertu.
- Przygotowuje wiadomość w formacie Discord Embed.
- Wykorzystuje Discord Webhook URL przechowywany w GitHub Secrets.
- Publikuje powiadomienie na wybranym kanale Discord.

## 3. Konfiguracja integracji w Langfuse

W Langfuse przejdź do konfiguracji projektu:

1. Otwórz **Project → Automations**.
2. Wybierz **Create Automation**.
3. Jako źródło zdarzenia wybierz **Alert**.
4. Wybierz akcję **GitHub Actions**.
5. Skonfiguruj połączenie z GitHub:
   - GitHub Personal Access Token.
   - Repository – repozytorium zawierające workflow.
   - Workflow – `langfuse-alert.yml`.
6. Skonfiguruj parametry uruchomienia workflow zgodnie z nazwami inputs zdefiniowanymi w pliku YAML.
7. Zapisz automatyzację.

Uwaga: nazwy i dostępność pól konfiguracyjnych mogą zależeć od wersji Langfuse. Nazwy parametrów przekazywanych przez integrację muszą odpowiadać wejściom zadeklarowanym w GitHub Actions.

## 4. Konfiguracja Alertu w Langfuse

1. Otworz zakladke Alerts
2. Kliknij przycisk Create Alert
3. W sekcji Metric definition wybierz Observations -> Count -> Time to first token
4. Nastepnie w Alert Contition ustaw Alert >= 1000
5. Warning >= 500
6. Ustal tytul
7. Wybierz Automatyzacje utworzona w punkcie 3
8. Kliknij przycisk Create Alert


## 5. Testowanie integracji
1. W aplikacji wykonaj prompt 
2. Z duzym prawdopodobienstwem TTFT promptu bedzie wyzszy niz 1 sek wiec alert powinine sie uruchomic i wiadomosc na discorda zostanie wyslana

