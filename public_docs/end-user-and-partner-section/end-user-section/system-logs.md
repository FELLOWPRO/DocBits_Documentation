# Dzienniki systemowe

Jeśli po imporcie brakuje dokumentu lub eksport się nie powiódł, wyszukaj numer dokumentu na stronie **Dzienniki Systemowe**. Porównaj komunikaty przed wystąpieniem błędu i po nim. Ustalisz, która usługa zgłosiła problem, kiedy do niego doszło i czy dotyczy też innych dokumentów.

## Dostęp i wybór karty

Jeśli masz [uprawnienia administratora](../../administration-and-setup/settings/global-settings/groups-users-and-permissions/users/admin-privileges.md), otwórz `/system-logs` w swoim środowisku DocBits lub wpisz **Dzienniki Systemowe** w [wyszukiwarce globalnej](global-quick-search.md). Jeśli nie masz dostępu, [utwórz zgłoszenie](technical-support-in-docbits/create-a-ticket.md). Dane o bieżącej sesji przeglądarki zbierzesz za pomocą [kolektora danych debugowania](debug-collector.md).

Nazwy kart są w języku angielskim. Zacznij od **Log Entries**.

| Karta | Funkcja |
| --- | --- |
| **System Overview** | Przykładowe wskaźniki dostępności systemu i przetwarzania dokumentów |
| **Performance Metrics** | Planowane wykresy wydajności według organizacji i dostawcy ułatwiające wykrycie opóźnień |
| **Error Analysis** | Planowane zestawienie powtarzających się błędów i częstości ich występowania |
| **Real-time Monitoring** | Planowany podgląd nowych wpisów w czasie rzeczywistym |
| **Service Health** | Planowane wskaźniki stanu poszczególnych usług |
| **Log Entries** | Wyszukiwanie, odczyt i eksport wpisów |

<figure><img src="../../.gitbook/assets/system-logs-overview-pl.png" alt="Karta System Overview w dziennikach systemowych ze wskaźnikiem HEALTHY"><figcaption><p>HEALTHY to stała wartość przykładowa. Przyczynę konkretnego błędu sprawdź na karcie Log Entries.</p></figcaption></figure>

## Wyszukiwanie operacji

1. Za pomocą ikon kalendarza ustaw pola **Data rozpoczęcia** i **Data zakończenia**. Początkowo lista obejmuje ostatnie siedem dni.
2. W polu **Poziom dziennika** wybierz na przykład **ERROR**. Pole **Praca** służy do wyboru usługi. Pierwsze zapytanie dotyczy `doc2-api`, nawet jeśli pole jest puste.
3. W polu **Wyszukaj tekst** wpisz numer dokumentu lub identyfikator partii. Kliknij **Zastosuj filtry**. Przycisk **Wyczyść** usuwa filtry i przywraca okres siedmiu dni. Wpisy pozostają w dzienniku.

<figure><img src="../../.gitbook/assets/system-logs-filters-pl.png" alt="Filtry daty, poziomu, usługi i tekstu oraz pięć liczników i nagłówki tabeli"><figcaption><p>Wartości liczników są zasłonięte. Wybierz Błędy, aby zobaczyć tylko wpisy tego poziomu.</p></figcaption></figure>

## Liczniki i treść komunikatów

Liczniki **Łączna liczba logów**, **Błędy**, **Ostrzeżenia**, **Informacje** i **Odpluskwić** uwzględniają usługę i wyszukiwany tekst. Ostatni licznik dotyczy wpisów DEBUG. Liczniki zawsze obejmują siedem dni, nawet gdy zmienisz daty na liście. Kliknij licznik, aby wybrać poziom, lub łączną liczbę wpisów, aby usunąć filtr poziomu.

Wybierz **Widok tabeli** i otwórz wiersz, aby odczytać znacznik czasu, poziom, usługę oraz pełną wiadomość. Strzałki pozwalają przechodzić między wpisami. Kliknij **×**, aby zamknąć szczegóły. Pod tabelą możesz zmienić stronę i liczbę wpisów na stronie.

## Eksport na potrzeby pomocy technicznej

Wybierz **Widok surowy**, aby odczytać te same wpisy w formie tekstowej. Kliknij **Eksportuj dzienniki**, aby pobrać przefiltrowane dane w pliku tekstowym.

<figure><img src="../../.gitbook/assets/system-logs-raw-pl.png" alt="Przycisk eksportu obok przełączników widoku tabeli i widoku surowego"><figcaption><p>Przycisk eksportu pojawia się w widoku surowym.</p></figcaption></figure>

Przed dołączeniem pliku do zgłoszenia sprawdź daty i treść wiadomości. Usuń informacje poufne. Jeśli lista się nie wczytuje, podaj w zgłoszeniu godzinę, nazwę usługi i wyświetlony komunikat błędu.
