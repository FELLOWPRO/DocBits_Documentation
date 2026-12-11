# Automatyzacje

Automatyzacja uruchamia zadanie według harmonogramu, jako Ty. Opisujesz, co zrobić i kiedy, a asystent DocBits to wykonuje. Wynik i ewentualne oczekujące zatwierdzenie docierają do Ciebie jako powiadomienia w prawym górnym rogu.

Typowe zastosowania: tygodniowy raport o wygasających certyfikatach, poniedziałkowa lista umów, które kończą się w ciągu 90 dni, zestawienie nowych dokumentów w bazie wiedzy.

## Lista automatyzacji

Otwórz **Company Brain** → **Automatyzacje**. Każda karta pokazuje nazwę, harmonogram, na przykład „Co pon. o 07:00”, oraz status:

| Status | Znaczenie |
| --- | --- |
| **Wstrzymano** | Automatyzacja nie uruchamia się sama. |
| **Next** z godziną | Następne zaplanowane uruchomienie. |
| **Ended** | Jednorazowy harmonogram, który już się wykonał. Uruchom go teraz albo zmień czas uruchomienia, zanim go wznowisz. |

<figure><img src="../../.gitbook/assets/cb-automations-pl.png" alt="Karta Automatyzacje z kartami harmonogramów tygodniowych, każdy Co pon. o 07:00 i oznaczony Wstrzymano, oraz karta Nowa automatyzacja"><figcaption><p>Lista automatyzacji. Tygodniowe harmonogramy szablonów branżowych zaczynają jako Wstrzymano.</p></figcaption></figure>

Każda karta ma trzy ikony: **uruchom teraz** (odtwarzanie), **edytuj** (ołówek) i **usuń** (kosz). **Uruchom teraz** prosi o potwierdzenie i startuje jedno dodatkowe uruchomienie bez zmiany harmonogramu.

## Utwórz automatyzację ze zdania

1. Wybierz **Nowa automatyzacja**.
2. Napisz, co zrobić i kiedy, na przykład: w każdy piątek o 17:00 podsumuj aktualizacje bazy wiedzy o produktach z tego tygodnia.
3. Wybierz **Kontynuuj z asystentem**. Asystent zamienia tekst w automatyzację. Wybierz **Skonfiguruj ręcznie**, aby wypełnić pola samodzielnie.

<figure><img src="../../.gitbook/assets/cb-automation-describe-pl.png" alt="Okno Utwórz zadanie za pomocą asystenta z polem Opis zadania i przyciskami Skonfiguruj ręcznie i Kontynuuj z asystentem"><figcaption><p>Okno „Utwórz zadanie za pomocą asystenta”.</p></figcaption></figure>

## Pola automatyzacji

| Pole | Co robi |
| --- | --- |
| **Name** | Wyświetlane na liście i w powiadomieniach. |
| **Task** | Napisz, co zrobić, z jakich źródeł korzystać i jak przedstawić wynik. Wskaż agentów, którzy mają wykonać części zadania, i ich zlecenia. Nikt nie obserwuje uruchomienia, więc asystent nie może zadawać Ci pytań. |
| **Schedule** | **Hourly**, **Daily**, **Weekdays**, **Weekly**, **Monthly**, **Once** lub **Custom cron** z pięcioma polami. Uruchomienia dzieli co najmniej 5 minut. Następne uruchomienia są pokazane w podglądzie. |
| **Timezone** | Harmonogram podąża za zegarem tej strefy czasowej, łącznie ze zmianą czasu na letni. |
| **Access** | **Read only**, **Ask first** lub **Auto**. Zobacz [Zatwierdzenia i poziomy dostępu](approvals.md). |
| **Conversation** | Każde uruchomienie zaczyna nową rozmowę albo wszystkie uruchomienia dzielą jedną rozmowę, dzięki czemu asystent widzi wcześniejsze uruchomienia. |
| **Include the last successful result** | Zaczyna każdą nową rozmowę od ostatniego wyniku, co przydaje się przy podsumowaniach przyrostowych. |
| **If the last run is still going** | Co się dzieje, gdy nadchodzi termin kolejnego uruchomienia, a poprzednie jeszcze się nie zakończyło. |
| **Missed runs** | Co zrobić z uruchomieniami pominiętymi, gdy usługa nie działała. |
| **Approval wait** | Uruchomienie, które czeka na zatwierdzenie dłużej niż ten czas, kończy się błędem. |
| **Max run time** | Uruchomienie, które trwa dłużej, jest zatrzymywane. |
| **Enabled** | Włącza lub wyłącza harmonogram. |
| **Notify on success** | Powiadamia także o udanym uruchomieniu. Błędy, oczekujące zatwierdzenia i automatyczne wstrzymania zawsze wysyłają powiadomienie. |
| **Run model** | Każdą automatyzację uruchamia wbudowany asystent DocBits. Możesz wybrać inny model czatu albo zostawić domyślny. |

## Automatyzacje szablonów branżowych

Każdy szablon branżowy zawiera jedną automatyzację tygodniową, na przykład raport terminów, z harmonogramem „Co pon. o 07:00”. Zaczyna jako **Wstrzymano**. Włączasz ją polem **Enabled** w edytorze. Wynik pojawia się w historii asystenta. Nie ma dostarczania e-mailem.

## Usuwanie automatyzacji

Kosz zatrzymuje trwające uruchomienie i usuwa uruchomienia, rozmowy oraz stałe zatwierdzenia tej automatyzacji. Nie można tego cofnąć.

## Ograniczenia

* Automatyzacja nikogo nie pyta w trakcie działania. Zmiany wymagające zatwierdzenia wstrzymują ją i wysyłają Ci powiadomienie.
* Tygodniowe raporty szablonów to automatyczny wstępny wybór, a nie pełna lista terminów. Sprawdź źródła.
* W naszych testach przegląd tygodniowy uruchomiony ręcznie zakończył się powodzeniem w ośmiu z dziewięciu szablonów branżowych. Sprawdziliśmy wynik pod kątem powodzenia i formy, a nie poprawność każdego wiersza.
