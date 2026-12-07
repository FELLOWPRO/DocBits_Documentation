# Dziennik aktywności

<figure><img src="../../../.gitbook/assets/dbdc-815-activity-logs-service-pl-20261031.png" alt="Dziennik aktywności w polskim interfejsie: kolumna Praca wskazuje usługę, która wygenerowała wpis, i odpowiada filtrowi Praca. Wpisy dziennika i metadane eksportu pozostają poza kadrem."><figcaption><p>Dziennik aktywności w polskim interfejsie: kolumna Praca wskazuje usługę, która wygenerowała wpis, i odpowiada filtrowi Praca. Wpisy dziennika i metadane eksportu pozostają poza kadrem.</p></figcaption></figure>

Activity Logging zapewnia podgląd zdarzeń systemowych we wszystkich usługach DocBits w czasie rzeczywistym. Używaj go do monitorowania przetwarzania, diagnozowania błędów i audytu zachowania systemu. Typowe pytania, na które odpowiada: dlaczego import lub eksport dokumentu się nie powiódł? Która usługa zgłosiła błąd i kiedy?

Otwórz go w **Settings → System & Administration → Activity Logging**. Strona jest dostępna dla administratorów.

## Powiązane strony

| Strona | Co pokazuje |
|------|---------------|
| [Analytics](analytics.md) | Wykresy i metryki systemu, dostępne z banera na tej stronie. |
| [Access Audit](access-audit.md) | Kto miał dostęp do czego i kiedy. |
| [Zarządzanie zadaniami](task-management.md) | Zaplanowane zadania w tle i czasy ich uruchomień. |
| [Synchronizacja danych](data-synchronization.md) | Kiedy dane podstawowe były ostatnio synchronizowane. |
| [Ustawienia wyszukiwania pełnotekstowego](fulltext-search-settings.md) | Co DocBits indeksuje na potrzeby wyszukiwania. |

## Baner analityczny

U góry strony baner prowadzi do **Analytics Dashboard** z wykresami, metrykami i monitorowaniem w czasie rzeczywistym.

## Filtry

| Filtr | Opis |
|--------|-------------|
| **Time Range** | Wybierz okno czasowe (np. Today, Last 7 Days, Last 30 Days). |
| **Severity** | Włączaj lub wyłączaj poziomy ważności: **Debug**, **Info**, **Warning**, **Error**. Każdy znacznik pokazuje bieżącą liczbę. |
| **Service** | Filtruj logi według usługi (np. api, auth, api-service). |
| **Search logs** | Wyszukiwanie pełnotekstowe w komunikatach logów. |

## Tabela logów

| Kolumna | Opis |
|--------|-------------|
| **Timestamp** | Data i godzina wystąpienia zdarzenia. Z możliwością sortowania. |
| **Severity** | Kolorowa plakietka: Info (niebieska), Warning (żółta), Error (czerwona), Debug (szara). |
| **Service** | Usługa, która wygenerowała log (np. api, auth, ocr, export). |
| **Message** | Pełny komunikat logu ze szczegółami zdarzenia. |

Wyniki są podzielone na strony — użyj elementów sterujących na dole, aby przechodzić między stronami.

## Szczegóły dziennika

Wybierz wiersz dziennika, aby otworzyć jego widok szczegółów. Podsumowanie pokazuje poziom ważności, znacznik czasu, usługę i identyfikator logu, a poniżej komunikat zdarzenia.

Sekcja **Log Details** zawiera kompletne zdarzenie w formacie JSON. W zależności od zdarzenia może ono obejmować metadane, takie jak źródło, środowisko, użytkownik, zasób, akcja oraz informacje o sieci lub kliencie. Pola bez wartości mogą być wyświetlane jako `null`.

Wybierz ikonę kopiowania w prawym dolnym rogu sekcji **Log Details**, aby skopiować kompletny rekord JSON do schowka. Użyj strzałki wstecz obok **Activity Logging**, aby wrócić do listy.

## Akcje w stopce

| Akcja | Opis |
|--------|-------------|
| **Auto-refresh** | Przełącznik automatycznego odświeżania widoku logów w regularnych odstępach. |
| **Refresh Now** | Ręczne odświeżenie danych logów. |
| **Export JSON** | Eksportuje bieżące przefiltrowane logi jako plik JSON. Najpierw ustaw filtry, aby wyeksportować tylko to, czego potrzebujesz. |
| **Download Logs** | Pobiera kompletne dane logów, niezależnie od filtrów. |
