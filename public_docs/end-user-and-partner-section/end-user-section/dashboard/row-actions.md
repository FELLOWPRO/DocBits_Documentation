---
description: "Opis wszystkich akcji w wierszu pulpitu: ikony duplikatów i każdej pozycji menu Akcje, wraz z przeznaczeniem, skutkami, widocznością i ryzykiem."
---

# Akcje w wierszu

Kolumna **Akcje** pulpitu zawiera dla każdego dokumentu dwa elementy: ikonę wskazującą możliwe duplikaty oraz menu **Akcje** z trzema kropkami. Ta strona opisuje każdą pozycję: do czego służy, co dokładnie robi z dokumentem, kto ją widzi i na co zwrócić uwagę.

To, które pozycje widzisz, zależy od Twoich uprawnień, statusu dokumentu, ustawień organizacji i aktywnych modułów. Pozycja, która nie dotyczy danego dokumentu, nie jest wyświetlana. Jeśli brakuje oczekiwanej pozycji, sprawdź najpierw warunki w poniższej tabeli, a następnie zapytaj administratora.

<!-- screenshots pending: scenes to capture on the new UI (synthetic data, document values hidden), file names row-actions-<entry>-20261208.png:
1. row-actions-menu: dashboard row with the orange duplicate icon and the fully opened Actions menu (administrator, status Ready for validation, workflows on, assistant on, preview file present)
2. row-actions-duplicates: duplicate panel below the table
3. row-actions-assign-to: Assign to dialog (sub-organization, User or Group, user)
4. row-actions-document-flow: Document flow page opened from the dashboard
5. row-actions-restart-with-pages: Restart with pages dialog, both modes (All pages and from 1 to N)
6. row-actions-restart-workflows: confirmation dialog and result message
7. row-actions-delete: delete confirmation
8. row-actions-document-logs: Document Logs popup
9. row-actions-workflow-logs: Workflow Logs side panel (existing image workflow-logs-panel-20261207.png)
10. row-actions-rule-execution-logs: Rule Execution Logs dialog (existing image rule-execution-logs-dashboard-dialog-20261207.png)
11. row-actions-analyze: Analyze panel next to the table
12. row-actions-download: Download entries incl. ZUGFeRD, Peppol, annotated and Download preview files for an e-invoice
Repeat for the localized branches after the English page is merged. -->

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
| **Usuwać** | Usuwa dokument po potwierdzeniu. | Możesz go usunąć, a on nie jest zakończony, wyeksportowany, w przepływie pracy, przetwarzany ani ponownie uruchamiany. |

Dalsze pozycje pojawiają się tylko w szczególnych sytuacjach, zobacz [Pozycje warunkowe](#pozycje-warunkowe).

## Pokaż duplikaty (pomarańczowa ikona)

**Cel:** sprawdzić, czy dokument został już wcześniej zaimportowany lub wprowadzony.

Pomarańczowa ikona duplikatów pojawia się obok menu Akcje przy dokumencie, który ma możliwe duplikaty. Jej podpowiedź brzmi **Pokaż duplikaty**. Wybierz ją, aby otworzyć panel duplikatów pod tabelą i porównać powiązane dokumenty. Ikona tylko wyświetla informacje i niczego w dokumentach nie zmienia.

Sposób wykrywania duplikatów przez DocBits ustawia się dla każdego typu dokumentu, zobacz [Wykrywanie duplikatów](../../../administration-and-setup/settings/global-settings/document-types/more-settings/duplicate-document-handling.md). Ikona to inny element niż czerwony wykrzyknik za menu, który sygnalizuje, że dokument wymaga ponownego uruchomienia.

## Uprawomocnić

**Cel:** sprawdzić i poprawić dokument.

**Uprawomocnić** otwiera dokument na ekranie walidacji, dokładnie tak jak kliknięcie jego wiersza. Pozycję widzisz, gdy możesz edytować dokument, a jego status na to pozwala. Nie jest oferowana dla dokumentów, które są przetwarzane, są w przepływie pracy, są ponownie uruchamiane, są zakończone, mają status błędu lub oczekują na potwierdzenie jakości.

## Przypisz do

**Cel:** przekazać dokument osobie lub zespołowi, który ma go przetworzyć.

**Przypisz do** otwiera okno dialogowe. Opcjonalnie wybierz najpierw podorganizację, zdecyduj, czy dokument trafia do **użytkownika** (**User**), czy do **grupy** (**Group**), następnie wybierz użytkownika lub grupę i potwierdź. Po tym lista zostaje odświeżona.

Pozycję widzisz, jeśli możesz aktualizować dokument, dokument nie jest zakończony, w przepływie pracy, przetwarzany ani ponownie uruchamiany, a ustawienie organizacji **Przypisz do** Ci na to pozwala: **Tylko dla administratora** (tylko administratorzy, ustawienie domyślne) lub **Wszyscy użytkownicy**. Zobacz [Ustawienia pulpitu](../../../administration-and-setup/settings/global-settings/dashboard/README.md).

## Przepływ dokumentów

**Cel:** zrozumieć, przez jakie etapy przetwarzania przeszedł dokument i gdzie utknął.

**Przepływ dokumentów** jest dostępny dla każdego dokumentu i otwiera historię przetwarzania na osobnej stronie jako ponumerowane karty z modułem, statusem, czasem trwania i dziennikami każdego etapu. Jak czytać karty, opisuje strona [Przepływ dokumentu](document-flow.md).

## Pobierać

**Cel:** odzyskać oryginalny plik.

**Pobierać** zapisuje oryginalny plik dokumentu. Pozycja jest widoczna, jeśli możesz wyświetlać dokument, a on nie jest przetwarzany ani ponownie uruchamiany. Dalsze pozycje, takie jak **Download ZUGFeRD**, **Download Peppol** czy **Download annotated**, pojawiają się tylko tam, gdzie dokument ma dany format; zobacz [Pozycje warunkowe](#pozycje-warunkowe).

## Pobierz pliki podglądu

**Cel:** przeczytać dokument elektroniczny (na przykład e-fakturę) w formie czytelnej dla człowieka.

**Pobierz pliki podglądu** zapisuje czytelny plik PDF z podglądem, który DocBits utworzył dla dokumentu elektronicznego. Pozycja jest widoczna tylko dla dokumentów, które mają taki plik podglądu; zeskanowane dokumenty i zwykłe pliki PDF zwykle go nie mają.

## Uruchom ponownie

**Cel:** przetworzyć dokument od początku, na przykład po zmianie ustawień wpływających na ekstrakcję lub gdy przetwarzanie zakończyło się błędem.

**Uruchom ponownie** przetwarza dokument ponownie z pliku oryginalnego. DocBits usuwa wyodrębnione dane, status dopasowania zamówień (PO), ostrzeżenia, przypisanie grupy i dziennik eksportu dokumentu, a następnie wykonuje całe przetwarzanie od nowa. Wprowadzone przez Ciebie poprawki nie są zachowywane.

**Kto widzi pozycję:** administratorzy lub inni użytkownicy, jeśli pozwala na to ustawienie organizacji **Uruchom ponownie** (**Tylko dla administratora**, **Tylko administrator i przypisany**, **Wszyscy użytkownicy**) i mogą oni aktualizować dokument. Dla użytkowników niebędących administratorami status musi być **Gotowy do walidacji**, statusem błędu lub **Błędem eksportu**, albo dokument musi być oznaczony jako wymagający ponownego uruchomienia. Zakończonych dokumentów nie można uruchomić ponownie.

**Ograniczenia:** dokumentu, który jest już przetwarzany, nie można uruchomić ponownie, chyba że jest oznaczony jako wymagający ponownego uruchomienia. Jeśli organizacja blokuje zakończone dokumenty, zablokowany dokument zostanie odrzucony. Dokument oczekujący na potwierdzenie jakości jest tylko potwierdzany i nie jest wyodrębniany ponownie.

{% hint style="warning" %}
Ponowne uruchomienie usuwa wyodrębnione dane i Twoje poprawki. Najpierw sprawdź komunikaty przetwarzania (zobacz [Przepływ dokumentu](document-flow.md)) i użyj [Ponowne uruchamianie przepływów pracy](#ponowne-uruchamianie-przepływów-pracy), jeśli ponownie muszą zostać uruchomione tylko przepływy pracy.
{% endhint %}

## Uruchom ponownie ze stronami

**Cel:** przetworzyć tylko pierwsze strony bardzo długiego dokumentu albo wszystkie strony dokumentu, który został obcięty.

**Uruchom ponownie ze stronami** działa tak samo jak **Uruchom ponownie**, ale najpierw pyta, ile stron przetworzyć. W oknie dialogowym wybierz **All pages** albo zakres **from 1 to** i liczbę (początek to zawsze strona 1; wartość domyślna to 5), a następnie wybierz **Restart**. Dokument jest przetwarzany ponownie z pliku oryginalnego, tylko do podanej strony. Limit jest zapisywany przy dokumencie, więc kolejne zwykłe ponowne uruchomienia go zachowują, dopóki nie wybierzesz **All pages**. Nieprawidłowe wartości są odrzucane.

Obowiązują te same zasady widoczności co dla **Uruchom ponownie**, a pozycja nie jest dostępna, gdy dokument oczekuje na potwierdzenie jakości. Obowiązuje też to samo ostrzeżenie o usuwanych danych.

## Ponowne uruchamianie przepływów pracy

**Cel:** ponownie uruchomić przepływy pracy dokumentu bez ponownej ekstrakcji.

**Ponowne uruchamianie przepływów pracy** zachowuje zebrane dane bez zmian. Przepływy pracy należące do bieżącego statusu dokumentu uruchamiają się ponownie. Okno potwierdzenia pokazuje, ilu dokumentów dotyczy akcja; potem komunikat informuje, ile przepływów pracy zostało uruchomionych, pominiętych lub zakończonych niepowodzeniem. Dokument jest liczony jako zakończony niepowodzeniem, jeśli nie mógł zostać uruchomiony żaden przepływ pracy, na przykład gdy obowiązuje czas oczekiwania lub limit wykonań.

Pozycja jest widoczna dla administratorów, gdy przepływy pracy są włączone, i tylko dla dokumentów, które oczekują na sprawdzenie lub zatwierdzenie, zostały odrzucone albo mają status błędu. Dokumenty wyeksportowane są celowo wyłączone, aby uniknąć podwójnego eksportu. Wyniki znajdziesz w [dziennikach przepływów pracy](../../../administration-and-setup/workflow/workflow-logs.md).

## Dzienniki dokumentów

**Cel:** zobaczyć, co się stało z dokumentem i kto zmienił jego status.

**Dzienniki dokumentów** otwierają okno z zapisanymi wpisami (**Modified By/On**, **Description**, **Previous Status**, **Current Status**). Szczegóły okna opisuje sekcja [Dzienniki dokumentów](README.md#dzienniki-dokumentów) w przewodniku po pulpicie. Pozycja jest zawsze widoczna.

## Dzienniki przepływu pracy

**Cel:** sprawdzić, które przepływy pracy zostały uruchomione dla dokumentu i z jakim wynikiem.

**Dzienniki przepływu pracy** otwierają obok tabeli panel boczny z uruchomieniami przepływów pracy dla dokumentu; można go otworzyć jako pełną stronę. Pozycja jest widoczna dla administratorów, gdy przepływy pracy są włączone. Zobacz [Dzienniki przepływów pracy](../../../administration-and-setup/workflow/workflow-logs.md).

## Rejestry wykonywania reguł

**Cel:** dowiedzieć się, dlaczego reguła walidacji, transformacji lub wyboru układu zadziałała, zmieniła wartość albo nie zareagowała.

**Rejestry wykonywania reguł** otwierają dziennik reguł dla dokumentu w oknie pełnoekranowym; dokument i jego typ są już wypełnione. Widok jest tylko do odczytu. Pozycja jest widoczna dla administratorów, gdy typ dokumentu korzysta z funkcji Zarządzaj układami, Reguł transformacji lub Niestandardowych reguł walidacji. Zobacz [Rejestry wykonywania reguł](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md).

## Analizować

**Cel:** uzyskać wyjaśnienie, jak dokument został przetworzony, wraz z czasami.

**Analizować** otwiera analizę dokumentu wykonaną przez asystenta w panelu obok tabeli; w wąskich oknach panel nakłada się na tabelę. Ponowny wybór **Analizować** dla tego samego dokumentu uruchamia analizę od nowa. Pozycja jest dostępna, gdy administrator włączył **Asystenta walidacji** w **Ustawienia → Organizacja i dostęp → Informacje o firmie → Asystenci**; zobacz [Informacje o firmie](../../../administration-and-setup/settings/global-settings/company-information/README.md). Ta sama analiza otwiera się z okna statusu. Jeśli dla dokumentu nie zapisano czasów przetwarzania, panel informuje o tym.

## Usuwać

**Cel:** usunąć niepotrzebne dokumenty, takie jak testowe wgrania lub duplikaty.

**Usuwać** usuwa dokument z pulpitu po potwierdzeniu ostrzeżenia **Dokument zostanie usunięty** (*Document will be deleted*). Potrzebujesz uprawnienia do usuwania dokumentu. Dokumentów już wyeksportowanych lub zakończonych oraz dokumentów w trakcie przetwarzania (uruchomionych, w przepływie pracy, ponownie uruchamianych) nie można usunąć.

Usunięcie oznacza dokument jako usunięty (miękkie usuwanie); jak długo usunięte dokumenty są przechowywane, opisuje strona [Wygaśnięcie dokumentów](../../../administration-and-setup/settings/document-processing/documents-expiry.md). Gdy usuwasz kilka dokumentów naraz i niektórych nie można usunąć, komunikat podaje powody.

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
