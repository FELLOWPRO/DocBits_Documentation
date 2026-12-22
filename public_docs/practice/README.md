# Co chcesz zrobić w DocBits?

[Sprawdź fakturę w 5 minut](invoice-check.md) · [20 przykładów wyszukiwania](search-examples.md) · [Diagnostyka według objawów](diagnosis.md) · [Konfiguracja i odbiór](implementation.md)

[Pierwsza faktura w 15 minut](first-invoice.md) · [50 przykładów według zadania](50-cases.md) · [Przykłady](../advanced-functions-and-tools/docbits-mcp/examples.md)

## Co nie działa?

**Brak faktury** · Przed ponownym przesłaniem sprawdź filtry i ostatni udany import. [Import](../administration-and-setup/settings/document-processing/import/README.md)

**Czerwone pole** · Porównaj tekst OCR z oryginałem i znajdź regułę, która oznaczyła pole. [Logi wykonania reguł](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

**Rozbieżność z zamówieniem** · Sprawdź numer, dostawcę i jednostkę. Z kwoty 118 EUR po dopasowaniu 50 EUR pozostaje 68 EUR. [Ekran dopasowywania zamówień zakupu](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

**Oczekiwanie na zatwierdzenie** · Sprawdź bieżący etap w historii zatwierdzeń, a następnie zastępstwo, jeśli jest dostępne. [Historia zatwierdzeń](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

**Niepewny wynik eksportu** · Przed ponowieniem eksportu porównaj system docelowy, czas i zewnętrzny identyfikator dokumentu. [Lista kontrolna integracji LN i CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

## Dostęp i zmiany

Stanowisko nie nadaje uprawnień. Potrzebujesz dostępu do ustawień i włączonego asystenta. W dokumencie asystent walidacji wyjaśnia blokujące pola. MCP korzysta z uprawnień połączonego konta.

[Kontrola Dostępu](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Asystent ustawień](../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../advanced-functions-and-tools/docbits-mcp/README.md)

## Klient · Znajdź i sprawdź fakturę <a href="#role-1" id="role-1"></a>

Sprawdź organizację i status faktury. Otwórz dokument i porównaj zaznaczony obszar z oryginałem. Jeśli nie masz dostępu do ustawień, podaj administratorowi identyfikator dokumentu i godzinę.

[Pierwsza faktura w 15 minut](first-invoice.md) · [Globalne Szybkie Wyszukiwanie](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Ekran walidacji](../end-user-and-partner-section/end-user-section/validation-screen/README.md) · [Ekran dopasowywania zamówień zakupu](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

[Klient · brakuje faktur](50-cases.md#chat-1)

## Młodszy konsultant · Skonfiguruj typ dokumentu <a href="#role-2" id="role-2"></a>

Dla faktury korygującej sprawdź aktywny typ dokumentu, grupę pól i dane podstawowe. Przetestuj pole wymagane z zamówieniem, bez zamówienia i przy pustym numerze faktury. Pozostaw szkic nieaktywny do odbioru.

[Aktywacja](../administration-and-setup/settings/global-settings/document-types/activation.md) · [Dodawanie i Edytowanie Pól](../administration-and-setup/settings/global-settings/document-types/fields/adding-and-editing-fields.md) · [Ustawienia danych głównych](../administration-and-setup/settings/global-settings/document-types/fields/master-data-settings.md) · [Niestandardowe reguły walidacji](../administration-and-setup/settings/global-settings/document-types/custom-validation-rules.md) · [Import](../administration-and-setup/settings/document-processing/import/README.md)

[Młodszy konsultant · konfiguracja faktur korygujących](50-cases.md#chat-2)

## Starszy konsultant · Znajdź przyczynę błędu <a href="#role-3" id="role-3"></a>

Znajdź pierwszy nieoczekiwany krok na podstawie identyfikatora, czasu i wersji reguły. Porównaj z poprawnym dokumentem tego samego dostawcy. Osobno sprawdź jednostkę, ilość i cenę.

[Logi wykonania reguł](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md) · [Która ścieżka ekstrakcji została użyta?](../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) · [Przewodnik Diagnostyczny Eksportu M3 API](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md) · [Lista kontrolna integracji LN i CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

[Starszy konsultant · sprawdzanie reguły](50-cases.md#chat-3)

## Administrator organizacji · Sprawdź dostęp i działanie systemu <a href="#role-4" id="role-4"></a>

Codziennie sprawdzaj oczekujące importy i eksporty. Co tydzień grupuj błędy według źródła i reguły. Co miesiąc sprawdzaj uprawnienia grup i zastępstwa. Zapisuj organizację, poprzednią wartość i oczekiwany efekt każdej zmiany.

[Settings Assistant: co potrafi czat](../administration-and-setup/settings/settings-assistant/settings-assistant-chat.md) · [Kontrola Dostępu](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Zastępstwo przy zatwierdzaniu](../end-user-and-partner-section/end-user-section/approval-delegation.md) · [Dziennik i historia](../administration-and-setup/setup/testing/testing-module/logs.md)

[Administrator organizacji · zmiana odczytu kodów QR](50-cases.md#chat-5)

Poproś o pokazanie skutków wyłączenia odczytu kodów QR. Nazwa techniczna na zrzucie jest opcjonalna. Łącze otwiera ustawienie. Przycisk **Zastosuj** otwiera podgląd.

<figure><img src="../.gitbook/assets/mcp-assistant-confirm-20261212-pl.png" alt="Podgląd zmiany odczytu kodów QR dla całej organizacji" width="375"><figcaption><p>Podgląd zmiany odczytu kodów QR dla całej organizacji</p></figcaption></figure>

Sprawdź organizację i zmianę z **włączone na wyłączone**. Anulowanie pozostawi wartość bez zmian, jak w tym przykładzie. Potwierdź dopiero po weryfikacji i akceptacji zmiany. Odczytaj wartość ponownie i sprawdź czas na cofnięcie, jeśli ta opcja jest dostępna.

## Partner · Przygotuj odbiór u klienta <a href="#role-5" id="role-5"></a>

Sprawdź środowisko, organizację i włączone moduły. Używaj fikcyjnych dokumentów. Zapisz oczekiwany i rzeczywisty wynik, wersję oraz osobę odpowiedzialną. Sprawdź grupy i odwołania w każdej organizacji osobno.

[Automatyzacja Testów Faktur z DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Szablony](../administration-and-setup/setup/testing/testing-module/templates.md) · [Dane wejściowe](../administration-and-setup/setup/testing/testing-module/inputs.md) · [Dziennik i historia](../administration-and-setup/setup/testing/testing-module/logs.md)

## Trzy scenariusze zatwierdzania do sprawdzenia

Sprawdź dokładną wartość progową i najmniejszą kwotę powyżej progu. [Przykład Advanced: kierowanie faktur](../administration-and-setup/workflow/workflow-learning-path/advanced-workflow-case-study.md)

Jeśli zastępstwa są dostępne, wykonaj test przed nieobecnością, w jej trakcie i po niej. [Zastępstwo przy zatwierdzaniu](../end-user-and-partner-section/end-user-section/approval-delegation.md)

Dla dwóch etapów sprawdź odbiorców według miejsca powstawania kosztów i ich kolejność. Gdy brakuje przypisania, zgłoś sprawę przełożonemu i zatrzymaj eksport. [Konfiguruj i testuj zatwierdzenia faktur](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)

[Dwuetapowe zatwierdzanie z tabelami decyzyjnymi](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/08d7e62168bc4fd0/index.html?v=short-workflow-two-step)

Brak wyników? Podaj w zgłoszeniu wyszukiwaną frazę, stronę, język i oczekiwany wynik. Usuń ze zrzutów dane klientów i dane logowania. [Utwórz zgłoszenie](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md)
