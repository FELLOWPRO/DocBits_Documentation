# Synchronizacja danych

Skorzystaj z tego przeglądu, gdy DocBits nie może znaleźć dostawcy, zamówienia zakupu lub innego oczekiwanego rekordu danych podstawowych. Pokazuje zarejestrowany czas synchronizacji dla każdego typu danych w bieżącej organizacji, a nie zawartość każdego zaimportowanego rekordu.

<figure><img src="../../../.gitbook/assets/guide-screenshots-20261027-data-sync-overview-pl.png" alt="Zapisane czasy synchronizacji dwóch typów danych i ostrzeżenie o danych starszych niż dwa tygodnie. Ten fragment nie potwierdza kompletności zaimportowanych danych."><figcaption><p>Zapisane czasy synchronizacji dwóch typów danych i ostrzeżenie o danych starszych niż dwa tygodnie. Ten fragment nie potwierdza kompletności zaimportowanych danych.</p></figcaption></figure>

## Sprawdź synchronizację

1. Potwierdź docelową organizację, właściwą suborganizację i firmę źródłową ERP.
2. Otwórz stronę **Data Synchronization** (`/settings/data-sync-settings`). Jest dostępna dla administratorów.
3. Znajdź właściwy **Data Type** i odczytaj jego **Last Synchronization Time** według skonfigurowanego formatu daty. Najnowsze aktualizacje są na początku.
4. Porównaj ten czas z oczekiwaną zmianą w źródle. Niedawna aktualizacja dostawców nic nie mówi o aktualności zamówień zakupu.
5. Znajdź faktycznie brakujący identyfikator w odpowiednim widoku danych podstawowych lub zamówień zakupu. Porównaj firmę, numer dostawcy/zamówienia i identyfikatory pozycji ze źródłem.
6. W przypadku brakujących lub nieaktualnych danych sprawdź kanał importu i jego dzienniki. Sprawdź wychodzącą wiadomość źródłową, organizację docelową, mapowanie i odpowiedź. Usuń przyczynę w integracji; ten przegląd nie ma przycisku uruchomienia ani ponowienia.
7. Po poprawnej aktualizacji odśwież ten przegląd i ponownie otwórz wyszukiwanie lub dokument. Sprawdź zarówno czas, jak i rzeczywiste wartości rekordu.

## Interpretacja wyniku

| Obserwacja | Następna kontrola |
| --- | --- |
| Brak wierszy | Organizacja, konfiguracja importu i to, czy zarejestrowano jakąkolwiek synchronizację. Pusty widok nie oznacza sukcesu. |
| Jeden stary typ danych | Prześledź ten typ niezależnie od pozostałych wierszy. |
| Ostrzeżenie o starych danych | Obecne ostrzeżenie może pojawić się bez wierszy lub gdy wszystkie aktualizacje są starsze niż dwa tygodnie. Twój proces może wymagać znacznie świeższych danych. |
| Świeży czas, brakujący rekord | Zakres źródła, identyfikatory, treść wiadomości, mapowanie i odpowiedź. Znacznik czasu nie dowodzi kompletności. |

Na potrzeby wsparcia zachowaj środowisko, organizację, typ danych, dotknięty identyfikator, oczekiwany czas aktualizacji oraz dokładny błąd lub identyfikator śledzenia wraz z odpowiednimi zanonimizowanymi dowodami.

Zobacz [Import danych podstawowych](../../../infor-integration-and-configuration/importing-customer-master-data/README.md), [Dziennik aktywności](README.md) i [Wyszukiwanie danych podstawowych](../document-processing/master-data-lookup.md).
