---
description: "Opis wszystkich akcji w wierszu pulpitu: ikony duplikatów i każdej pozycji menu Akcje, wraz z przeznaczeniem, skutkami, widocznością i ryzykiem."
---

# Akcje w wierszu

Kolumna **Akcje** pulpitu zawiera dla każdego dokumentu dwa elementy: ikonę wskazującą możliwe duplikaty oraz menu **Akcje** z trzema kropkami. Ta strona opisuje każdą pozycję: do czego służy, co dokładnie robi z dokumentem, kto ją widzi i na co zwrócić uwagę.

To, które pozycje widzisz, zależy od Twoich uprawnień, statusu dokumentu, ustawień organizacji i aktywnych modułów. Pozycja, która nie dotyczy danego dokumentu, nie jest wyświetlana. Jeśli brakuje oczekiwanej pozycji, sprawdź najpierw warunki w poniższej tabeli, a następnie zapytaj administratora.

<!-- screenshots pending: duplicate panel, restart workflows confirmation, workflow log panel, e-invoice download options -->

<figure><img src="../../../.gitbook/assets/row-actions-menu-0101-pl.png" alt="Działania dla faktury PDF oczekującej na weryfikację" width="248"><figcaption><p>Otwórz menu z trzema kropkami w wierszu faktury. Dla tej faktury dostępnych jest dziesięć działań. Opcje przepływu pracy zależą od warunków opisanych poniżej.</p></figcaption></figure>

## Wszystkie pozycje w skrócie

| Pozycja | Co robi | Kiedy jest widoczna |
| --- | --- | --- |
| Ikona duplikatów (pomarańczowa) | Otwiera panel duplikatów, aby porównać powiązane dokumenty. Niczego nie zmienia. | Dokument ma możliwe duplikaty. |
| **Uprawomocnić** | Otwiera dokument na ekranie walidacji. | Możesz edytować dokument, a on nie jest przetwarzany, w przepływie pracy, ponownie uruchamiany, zakończony, w statusie błędu ani nie oczekuje na potwierdzenie jakości. |
| **Przypisz do** | Przypisuje dokument użytkownikowi lub grupie. | Możesz aktualizować dokument, nie jest on zakończony, w przepływie pracy, przetwarzany ani ponownie uruchamiany, a ustawienie **Przypisz do** na to pozwala. |
| **Przepływ dokumentów** | Pokazuje etapy przetwarzania jako ponumerowane karty. | Zawsze. |
| **Pobierać** | Zapisuje oryginalny plik. | Możesz wyświetlać dokument, a on nie jest przetwarzany ani ponownie uruchamiany. |
| **Pobierz pliki podglądu** | Zapisuje czytelny plik PDF z podglądem dokumentu elektronicznego. | Dokument ma plik podglądu. |
| **Uruchom ponownie** | Przetwarza dokument ponownie z pliku oryginalnego. Usuwa wyodrębnione dane. | Administratorzy lub użytkownicy, którym pozwala na to ustawienie **Uruchom ponownie**, zależnie od statusu. |
| **Uruchom ponownie ze stronami** | Jak **Uruchom ponownie**, ale ograniczone do pierwszych stron. | Tak samo jak **Uruchom ponownie**, ale nie wtedy, gdy dokument oczekuje na potwierdzenie jakości. |
| **Ponowne uruchamianie przepływów pracy** | Ponownie uruchamia przepływy pracy dla bieżącego statusu. Zachowuje wszystkie dane. | Administratorzy, przy włączonych przepływach pracy i tylko w określonych statusach. |
| **Dzienniki dokumentów** | Pokazuje zapisaną historię dokumentu. | Zawsze. |
| **Dzienniki przepływu pracy** | Pokazuje uruchomienia przepływów pracy dla dokumentu. | Administratorzy, przy włączonych przepływach pracy. |
| **Rejestry wykonywania reguł** | Pokazuje, co reguły zrobiły z dokumentem. | Administratorzy, gdy typ dokumentu korzysta z funkcji reguł. |
| **Analizować** | Otwiera analizę dokumentu wykonaną przez asystenta. | Włączony jest **Asystent walidacji**. |
| **Usuń** | Usuwa dokument po potwierdzeniu. | Możesz go usunąć, a on nie jest zakończony, wyeksportowany, w przepływie pracy, przetwarzany ani ponownie uruchamiany. |

Dalsze pozycje pojawiają się tylko w szczególnych sytuacjach, zobacz [Pozycje warunkowe](#pozycje-warunkowe).

## Pokaż duplikaty (pomarańczowa ikona)

**Cel:** sprawdzić, czy dokument został już wcześniej zaimportowany lub wprowadzony.

Pomarańczowa ikona duplikatów pojawia się obok menu Akcje przy dokumencie, który ma możliwe duplikaty. Jej podpowiedź brzmi **Pokaż duplikaty**. Wybierz ją, aby otworzyć panel duplikatów pod tabelą i porównać powiązane dokumenty. Ikona tylko wyświetla informacje i niczego w dokumentach nie zmienia.

Sposób wykrywania duplikatów przez DocBits ustawia się dla każdego typu dokumentu, zobacz [Wykrywanie duplikatów](../../../administration-and-setup/settings/global-settings/document-types/more-settings/duplicate-document-handling.md). Ikona to inny element niż czerwony wykrzyknik za menu, który sygnalizuje, że dokument wymaga ponownego uruchomienia.

<figure><img src="../../../.gitbook/assets/row-actions-dup-0102-pl.png" alt="Możliwy duplikat z nazwą pliku, liczbą stron, datą importu i statusem" width="624"><figcaption><p>Porównaj znaleziony plik z wybranym dokumentem. Sam wynik wyszukiwania nie przesądza o tym, że dokument jest duplikatem.</p></figcaption></figure>

## Uprawomocnić

**Cel:** sprawdzić i poprawić dokument.

**Uprawomocnić** otwiera dokument na ekranie walidacji, dokładnie tak jak kliknięcie jego wiersza. Pozycję widzisz, gdy możesz edytować dokument, a jego status na to pozwala. Nie jest oferowana dla dokumentów, które są przetwarzane, są w przepływie pracy, są ponownie uruchamiane, są zakończone, mają status błędu lub oczekują na potwierdzenie jakości.

## Przypisz do

**Cel:** przekazać dokument osobie lub zespołowi, który ma go przetworzyć.

**Przypisz do** otwiera okno dialogowe. Opcjonalnie wybierz najpierw podorganizację, zdecyduj, czy dokument trafia do **użytkownika** (**User**), czy do **grupy** (**Group**), następnie wybierz użytkownika lub grupę i potwierdź. Po tym lista zostaje odświeżona.

Pozycję widzisz, jeśli możesz aktualizować dokument, dokument nie jest zakończony, w przepływie pracy, przetwarzany ani ponownie uruchamiany, a ustawienie organizacji **Przypisz do** Ci na to pozwala: **Tylko dla administratora** (tylko administratorzy, ustawienie domyślne) lub **Wszyscy użytkownicy**. Zobacz [Ustawienia pulpitu](../../../administration-and-setup/settings/global-settings/dashboard/README.md).

<figure><img src="../../../.gitbook/assets/row-actions-assign-0101-pl.png" alt="Wybór podorganizacji i odbiorcy" width="400"><figcaption><p>Wybierz użytkownika lub grupę. Przed zapisaniem sprawdź odbiorcę.</p></figcaption></figure>

## Przepływ dokumentów

**Cel:** zrozumieć, przez jakie etapy przetwarzania przeszedł dokument i gdzie utknął.

**Przepływ dokumentów** jest dostępny dla każdego dokumentu i otwiera historię przetwarzania na osobnej stronie jako ponumerowane karty z modułem, statusem, czasem trwania i dziennikami każdego etapu. Jak czytać karty, opisuje strona [Przepływ dokumentu](document-flow.md).

<figure><img src="../../../.gitbook/assets/row-actions-flow-0101-pl.png" alt="Postęp przetwarzania faktury" width="320"><figcaption><p>Z 15 kroków ukończono 12, a 3 nadal oczekują. Dlatego postęp wynosi 80%.</p></figcaption></figure>

## Pobierać

**Cel:** odzyskać oryginalny plik.

**Pobierać** zapisuje oryginalny plik dokumentu. Pozycja jest widoczna, jeśli możesz wyświetlać dokument, a on nie jest przetwarzany ani ponownie uruchamiany. Dalsze pozycje, takie jak **Download ZUGFeRD**, **Download Peppol** czy **Download annotated**, pojawiają się tylko tam, gdzie dokument ma dany format; zobacz [Pozycje warunkowe](#pozycje-warunkowe).

## Pobierz pliki podglądu

**Cel:** przeczytać dokument elektroniczny (na przykład e-fakturę) w formie czytelnej dla człowieka.

**Pobierz pliki podglądu** zapisuje czytelny plik PDF z podglądem, który DocBits utworzył dla dokumentu elektronicznego. Pozycja jest widoczna tylko dla dokumentów, które mają taki plik podglądu; zeskanowane dokumenty i zwykłe pliki PDF zwykle go nie mają.

<figure><img src="../../../.gitbook/assets/row-actions-xml-0102-pl.png" alt="Menu akcji dla faktury XML z dwiema opcjami pobierania" width="241"><figcaption><p>Wybierz „Pobierać”, aby zapisać oryginalny plik XML. Opcja „Pobierz pliki podglądu” zapisuje tę samą fakturę jako czytelny plik PDF.</p></figcaption></figure>

## Uruchom ponownie

**Cel:** przetworzyć dokument od początku, na przykład po zmianie ustawień wpływających na ekstrakcję lub gdy przetwarzanie zakończyło się błędem.

**Uruchom ponownie** przetwarza dokument ponownie z pliku oryginalnego. DocBits usuwa wyodrębnione dane, status dopasowania zamówień (PO), ostrzeżenia, przypisanie grupy i dziennik eksportu dokumentu, a następnie wykonuje całe przetwarzanie od nowa. Wprowadzone przez Ciebie poprawki nie są zachowywane.

**Kto widzi pozycję:** administratorzy lub inni użytkownicy, jeśli pozwala na to ustawienie organizacji **Uruchom ponownie** (**Tylko dla administratora**, **Tylko administrator i przypisany**, **Wszyscy użytkownicy**) i mogą oni aktualizować dokument. Dla użytkowników niebędących administratorami status musi być **Gotowy do walidacji**, statusem błędu lub **Błędem eksportu**, albo dokument musi być oznaczony jako wymagający ponownego uruchomienia. Zakończonych dokumentów nie można uruchomić ponownie.

**Ograniczenia:** dokumentu, który jest już przetwarzany, nie można uruchomić ponownie, chyba że jest oznaczony jako wymagający ponownego uruchomienia. Jeśli organizacja blokuje zakończone dokumenty, zablokowany dokument zostanie odrzucony. Dokument oczekujący na potwierdzenie jakości jest tylko potwierdzany i nie jest wyodrębniany ponownie.

{% hint style="warning" %}
Ponowne uruchomienie usuwa wyodrębnione dane i Twoje poprawki. Najpierw sprawdź komunikaty przetwarzania (zobacz [Przepływ dokumentu](document-flow.md)) i użyj [Ponowne uruchamianie przepływów pracy](#ponowne-uruchamianie-przeplywow-pracy), jeśli ponownie muszą zostać uruchomione tylko przepływy pracy.
{% endhint %}

## Uruchom ponownie ze stronami

**Cel:** przetworzyć tylko pierwsze strony bardzo długiego dokumentu albo wszystkie strony dokumentu, który został obcięty.

**Uruchom ponownie ze stronami** działa tak samo jak **Uruchom ponownie**, ale najpierw pyta, ile stron przetworzyć. Wybierz **Wszystkie strony**, aby przetworzyć cały plik. Jeśli wybierzesz **Zakres od**, w polu po prawej wpisz numer ostatniej strony. Przetwarzanie zaczyna się zawsze od strony 1 i domyślnie kończy się na stronie 5. Kliknij **Uruchom ponownie**. Dokument jest przetwarzany ponownie z pliku oryginalnego, tylko do podanej strony. Limit jest zapisywany przy dokumencie, więc kolejne zwykłe ponowne uruchomienia go zachowują, dopóki nie wybierzesz **Wszystkie strony**. Nieprawidłowe wartości są odrzucane.

Obowiązują te same zasady widoczności co dla **Uruchom ponownie**, a pozycja nie jest dostępna, gdy dokument oczekuje na potwierdzenie jakości. Obowiązuje też to samo ostrzeżenie o usuwanych danych.

<figure><img src="../../../.gitbook/assets/row-actions-range-0101-pl.png" alt="Zakres ograniczony do pierwszej strony" width="420"><figcaption><p>Zakres zawsze zaczyna się od strony 1. Aby przetworzyć tylko tę stronę, wpisz 1 w polu po prawej.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/row-actions-all-0101-pl.png" alt="Wybrane wszystkie strony" width="420"><figcaption><p>Wybierz wszystkie strony, aby przy ponownym uruchomieniu usunąć poprzednie ograniczenie.</p></figcaption></figure>

## Ponowne uruchamianie przepływów pracy

**Cel:** ponownie uruchomić przepływy pracy dokumentu bez ponownej ekstrakcji.

**Ponowne uruchamianie przepływów pracy** zachowuje zebrane dane bez zmian. Przepływy pracy należące do bieżącego statusu dokumentu uruchamiają się ponownie. Okno potwierdzenia pokazuje, ilu dokumentów dotyczy akcja; potem komunikat informuje, ile przepływów pracy zostało uruchomionych, pominiętych lub zakończonych niepowodzeniem. Dokument jest liczony jako zakończony niepowodzeniem, jeśli nie mógł zostać uruchomiony żaden przepływ pracy, na przykład gdy obowiązuje czas oczekiwania lub limit wykonań.

Pozycja jest widoczna dla administratorów, gdy przepływy pracy są włączone, i tylko dla dokumentów, które oczekują na sprawdzenie lub zatwierdzenie, zostały odrzucone albo mają status błędu. Dokumenty wyeksportowane są celowo wyłączone, aby uniknąć podwójnego eksportu. Wyniki znajdziesz w [dziennikach przepływów pracy](../../../administration-and-setup/workflow/workflow-logs.md).

Na liście **Wszystkie pasujące przepływy pracy** odznacz te przepływy, których nie chcesz uruchamiać ponownie. Przed potwierdzeniem sprawdź liczbę przepływów na przycisku. Wybierz **Anuluj**, aby zamknąć okno bez ponownego uruchamiania przepływów.

<figure><img src="../../../.gitbook/assets/row-actions-bulk-0102-pl.png" alt="Dwa przepływy pracy wybrane dla jednej faktury, „Akceptacja faktury” i „Sprawdzenie terminu płatności”" width="560"><figcaption><p>W tym przykładzie liczba 1 w pytaniu oznacza jeden wybrany dokument. Liczba 2 na przycisku wskazuje, ile przepływów pracy zostanie ponownie uruchomionych.</p></figcaption></figure>

## Dzienniki dokumentów

**Cel:** zobaczyć, co się stało z dokumentem i kto zmienił jego status.

**Dzienniki dokumentów** otwierają okno z zapisanymi wpisami (**Zmodyfikowano Przez/W Dniu**, **Opis**, **Poprzedni Status**, **Aktualny Status**). Szczegóły okna opisuje sekcja [Dzienniki dokumentów](README.md#dzienniki-dokumentow) w przewodniku po pulpicie. Pozycja jest zawsze widoczna.

<figure><img src="../../../.gitbook/assets/row-actions-logs-0101-pl.png" alt="Nagłówki kolumn dziennika dokumentu" width="800"><figcaption><p>Porównaj dwie ostatnie kolumny, aby sprawdzić zmianę statusu. Po lewej widać, kto i kiedy wprowadził zmianę, oraz jej opis.</p></figcaption></figure>

## Dzienniki przepływu pracy

**Cel:** sprawdzić, które przepływy pracy zostały uruchomione dla dokumentu i z jakim wynikiem.

**Dzienniki przepływu pracy** otwierają obok tabeli panel boczny z uruchomieniami przepływów pracy dla dokumentu; można go otworzyć jako pełną stronę. Pozycja jest widoczna dla administratorów, gdy przepływy pracy są włączone. Zobacz [Dzienniki przepływów pracy](../../../administration-and-setup/workflow/workflow-logs.md).

<figure><img src="../../../.gitbook/assets/row-actions-logs-0102-pl.png" alt="Wiersz dziennika z datą, godziną i czasem trwania pomyślnie zakończonego przepływu „Akceptacja faktury”" width="635"><figcaption><p>Zielony znacznik oznacza, że przepływ pracy zakończył się pomyślnie. Kliknij strzałkę po lewej stronie nazwy, aby zobaczyć szczegóły tego uruchomienia.</p></figcaption></figure>

## Rejestry wykonywania reguł

**Cel:** dowiedzieć się, dlaczego reguła walidacji, transformacji lub wyboru układu zadziałała, zmieniła wartość albo nie zareagowała.

**Rejestry wykonywania reguł** otwierają dziennik reguł dla dokumentu w oknie pełnoekranowym; dokument i jego typ są już wypełnione. Widok jest tylko do odczytu. Pozycja jest widoczna dla administratorów, gdy typ dokumentu korzysta z funkcji Zarządzaj układami, Reguł transformacji lub Niestandardowych reguł walidacji. Zobacz [Rejestry wykonywania reguł](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md).

<figure><img src="../../../.gitbook/assets/row-actions-rules-0101-pl.png" alt="Filtry dziennika wykonania reguł" width="508"><figcaption><p>Wybierz typ reguły i sprawdź, czy została wykonana oraz z jakim wynikiem.</p></figcaption></figure>

## Analizować

**Cel:** uzyskać wyjaśnienie, jak dokument został przetworzony, wraz z czasami.

**Analizować** otwiera analizę dokumentu wykonaną przez asystenta w panelu obok tabeli; w wąskich oknach panel nakłada się na tabelę. Ponowny wybór **Analizować** dla tego samego dokumentu uruchamia analizę od nowa. Pozycja jest dostępna, gdy administrator włączył **Asystenta walidacji** w **Ustawienia → Organizacja i dostęp → Informacje o firmie → Asystenci**; zobacz [Informacje o firmie](../../../administration-and-setup/settings/global-settings/company-information/README.md). Ta sama analiza otwiera się z okna statusu. Jeśli dla dokumentu nie zapisano czasów przetwarzania, panel informuje o tym.

<figure><img src="../../../.gitbook/assets/row-actions-analysis-0101-pl.png" alt="Czas trwania poszczególnych etapów przetwarzania" width="380"><figcaption><p>Ekstrakcja trwała 4,46 sekundy. Czas oczekiwania podano osobno. Niektóre etapy techniczne mają angielskie nazwy.</p></figcaption></figure>

## Usuwać

**Cel:** usunąć niepotrzebne dokumenty, takie jak testowe wgrania lub duplikaty.

**Usuń** usuwa dokument z pulpitu po potwierdzeniu ostrzeżenia **Dokument zostanie usunięty** (*Document will be deleted*). Potrzebujesz uprawnienia do usuwania dokumentu. Dokumentów już wyeksportowanych lub zakończonych oraz dokumentów w trakcie przetwarzania (uruchomionych, w przepływie pracy, ponownie uruchamianych) nie można usunąć.

Usunięcie oznacza dokument jako usunięty (miękkie usuwanie); jak długo usunięte dokumenty są przechowywane, opisuje strona [Wygaśnięcie dokumentów](../../../administration-and-setup/settings/document-processing/documents-expiry.md). Gdy usuwasz kilka dokumentów naraz i niektórych nie można usunąć, komunikat podaje powody.

<figure><img src="../../../.gitbook/assets/row-actions-delete-0101-pl.png" alt="Potwierdzenie usunięcia dokumentu" width="466"><figcaption><p>Anuluj operację, aby zachować dokument.</p></figcaption></figure>

## Pozycje warunkowe

Te pozycje pojawiają się tylko w szczególnych sytuacjach.

| Pozycja | Widoczna, gdy | Skutek |
| --- | --- | --- |
| **Download ZUGFeRD**, **Download Peppol**, **Download annotated** | Obowiązują warunki pozycji **Pobierać**, a dokument ma dany format. | Zapisuje plik w tym formacie. |
| **Go to export** | Dokument ma wynik eksportu z adresem. | Otwiera adres eksportu w nowej karcie przeglądarki. |
| **Restart export** | Możesz aktualizować dokument, a jego status to **Błąd eksportu** lub jest oznaczony jako wymagający ponownego uruchomienia. | Uruchamia eksport ponownie. |
| **Retry failed export** | Status **Błąd eksportu**. | Powtarza eksport tylko dla celów, które zakończyły się niepowodzeniem. |
| **Return to validation** | Jesteś administratorem, a opcja organizacji **Powrót do walidacji (wyeksportowane dokumenty)** jest włączona. | Przenosi wyeksportowany dokument z powrotem do walidacji. |
| **Unarchive** | Dokument jest zarchiwizowany, a Ty możesz go aktualizować. | Przywraca dokument z archiwum. |
| **Export history** | Status to **Błąd eksportu**, **Zakończono** (*Finished*) lub **Eksportowano**. | Pokazuje próby eksportu dokumentu. |

Zanim kilkakrotnie powtórzysz eksport, przeczytaj najpierw błąd eksportu; przyczyna zwykle leży w mapowaniu albo w systemie odbierającym.

## Powiązane strony

* [Pulpit](README.md)
* [Status dokumentów](document-status.md)
* [Przepływ dokumentu](document-flow.md)
