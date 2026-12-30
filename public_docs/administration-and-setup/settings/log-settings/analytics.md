# Analityka

> **This page describes a screen that DocBits no longer shows.** DocBits zastąpił stronę **Analytics** stroną **Activity & Audit**, a `/settings/analytics` otwiera teraz kartę **Sign-ins**. Zobacz [Logowania (aktywność i audyt)](../global-settings/groups-users-and-permissions/users/login-analytics.md). Poniższe sekcje opisują stary ekran.

Otwórz **Settings → Activity Logging → Analytics** za pomocą konta administratora organizacji. Strona łączy aktywność dzienników, zdarzenia uwierzytelniania, użycie API i przegląd dla kierownictwa. Zacznij od **Logs Analytics**. Wybierz **View Event Logs**, aby otworzyć listę zdarzeń i zbadać konkretny wpis.

<figure><img src="../../../.gitbook/assets/dbdc-13-analytics-overview-pl-20261030-final.png" alt="Aktualny polski widok Analityki w Dev z czterema zakładkami, filtrami czasu, poziomu i usługi oraz czterema kartami podsumowania"><figcaption><p>Aktualny polski widok Dev. Liczniki pochodzą ze środowiska testowego i będą inne w Twojej organizacji.</p></figcaption></figure>

## Zakładki

| Zakładka | Opis |
|----------|------|
| **Logs Analytics** | Rozkład poziomów dziennika, przebieg w czasie i podział według usług. |
| **Auth Security** | Zdarzenia uwierzytelniania, próby logowania i metryki bezpieczeństwa. |
| **API Metrics** | Liczba żądań API, czasy odpowiedzi i wskaźniki błędów. |
| **Executive Dashboard** | Przegląd dla administratorów organizacji; dostępność zależy od roli. |

Każda zakładka ma własne ustawienia okresu. Po zmianie zakładki ponownie sprawdź wybrany okres.

## Filtry dzienników

| Filtr | Opis |
|-------|------|
| **Time Range** | Wybierz **Last Hour**, **Today**, **Last 7 Days**, **Last 30 Days** lub **Custom**. Własny zakres udostępnia pola daty i godziny początku oraz końca. |
| **Severity** | Kliknij **Debug** (Debug), **Info**, **Warning** lub **Error**, aby uwzględnić lub wykluczyć dany poziom. Liczba na filtrze pokazuje bieżący wynik. |
| **Service** | Wybierz jedną lub kilka usług, których zdarzenia chcesz przejrzeć. W tym widoku etykieta Praca oznacza usługę rejestrującą zdarzenia. |

## Karty podsumowania

Pod filtrami znajdują się cztery karty:

| Karta | Opis |
|-------|------|
| **Peak Activity** | Moment największej liczby wpisów dziennika wraz z ich liczbą. |
| **Errors** | Liczba błędów w wybranym okresie. |
| **Warnings** | Liczba ostrzeżeń w wybranym okresie. |
| **Top Source** | Usługa generująca najwięcej wpisów dziennika wraz z ich liczbą. |

## Monitorowanie rzeczywistych użytkowników (RUM)

Gdy dostępna jest telemetria przeglądarki, sekcja RUM pokazuje metryki wydajności interfejsu. Dostępność danych zależy od środowiska i okresu. Pusty wykres, komunikat o braku danych lub wskaźnik ładowania nie jest wynikiem pomiaru.

## Wykresy dzienników i pobieranie

W **Logs Analytics** wybierz jeden z widoków:

| Widok | Opis |
|-------|------|
| **Severity** | Wykres kołowy rozkładu poziomów dziennika. |
| **Timeline** | Wykres liniowy liczby wpisów w czasie. |
| **Service** | Wykres słupkowy z podziałem według usług. |

Na wykresie **Timeline** otwórz menu w prawym górnym rogu i wybierz **Download SVG**, **Download PNG** lub **Download CSV**. Te opcje dotyczą wyświetlanego wykresu; inne wykresy mogą nie udostępniać takiego paska narzędzi.

Jeżeli brakuje danych, spróbuj rozszerzyć **Time Range** lub zmniejszyć liczbę filtrów **Severity**.

## Błędy JS ze śladami stosu

Jeśli ta karta jest dostępna, etykieta środowiska określa zakres błędów, na przykład **dev only**. Karta pokazuje niedawne wyjątki przeglądarki, z ograniczeniem do 24 godzin. **Copy all JSON** kopiuje wpisy aktualnie wczytane do tej karty, a nie cały dziennik zdarzeń. Przycisk jest nieaktywny, gdy lista jest pusta.

Jeżeli wpis jest dostępny, kliknij jego komunikat, aby rozwinąć ślad stosu. Akcje wiersza kopiują ten wpis jako JSON lub kopiują jego ślad stosu. Łącze do śladu pojawia się tylko wtedy, gdy wpis ma identyfikator śladu.

**Related guides** · [Rejestrowanie aktywności](README.md)