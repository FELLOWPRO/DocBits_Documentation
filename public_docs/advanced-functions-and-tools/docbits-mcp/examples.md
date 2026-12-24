# Przykłady

Po połączeniu DocBits MCP (zobacz [Konfiguracja](setup-and-configuration.md)) rozmawiasz z asystentem zwykłym językiem — to on dobiera dla Ciebie właściwe narzędzia DocBits. Poniżej znajdziesz realistyczne zadania, które wykonują klienci, wraz z przykładowym poleceniem, które wpiszesz, i narzędziami, których asystent używa w tle.

{% hint style="info" %}
Działa to tak samo w Claude Code, Gemini CLI i Codex — polecenia są pisane językiem naturalnym, a nie komendami.
{% endhint %}

## Szybka pomoc na czacie DocBits

Otwórz **Ustawienia** w DocBits i kliknij **żarówkę**. Wpisz krótkie pytanie na odpowiedniej stronie i naciśnij **Enter**. Nie musisz znać nazwy narzędzia. Asystent może używać angielskich nazw. W takim przypadku wybierz polską kartę pod odpowiedzią. Zrzuty przedstawiają nawigację w organizacji testowej i nie potwierdzają wywołania narzędzia MCP.

Pytanie zależy od zadania. Czat wymaga dostępu do ustawień i włączonego asystenta. Tylko administrator organizacji może zatwierdzić proponowane zmiany. Jeśli nie masz dostępu, przekaż pytanie administratorowi. Asystent walidacji w dokumencie wyjaśnia blokujące pola i nie może zmienić ustawień.

### Klient · brakuje faktur

> Gdzie sprawdzę błędy importu FTP i odstęp między próbami? Nie pokazuj danych połączenia i nic nie zmieniaj.

Otwórz stronę importu i zapytaj o błędy FTP. Przejdź do ustawienia z karty i sprawdź połączenie oraz ostatni import. Brak błędów uwierzytelniania nie gwarantuje udanego importu.

<figure><img src="../../.gitbook/assets/mcp-assistant-a04-20261212-pl.png" alt="Asystent ustawień · Gdzie sprawdzę błędy importu FTP i odstęp między próbami?" width="375"><figcaption><p>Asystent ustawień · Gdzie sprawdzę błędy importu FTP i odstęp między próbami?</p></figcaption></figure>

### Młodszy konsultant · konfiguracja faktur korygujących

> Gdzie znajdę ustawienia pól faktur korygujących (CREDIT_NOTE)? Pokaż link bez wprowadzania zmian.

W typach dokumentów zapytaj o pola faktur korygujących. Otwórz kartę pól i sprawdź odpowiednią grupę przed utworzeniem nowego pola.

<figure><img src="../../.gitbook/assets/mcp-assistant-a03-20261212-pl.png" alt="Asystent ustawień · Gdzie znajdę ustawienia pól faktur korygujących (CREDIT_NOTE)?" width="375"><figcaption><p>Asystent ustawień · Gdzie znajdę ustawienia pól faktur korygujących (CREDIT_NOTE)?</p></figcaption></figure>

### Starszy konsultant · sprawdzanie reguły

> Gdzie jest dziennik wykonania niestandardowych reguł walidacji (Rule Execution Log)? Pokaż link bez wprowadzania zmian.

Otwórz wskazany dziennik i odszukaj wykonanie według identyfikatora dokumentu. Ustal, która reguła oznaczyła pole, zanim rozważysz zmianę.

<figure><img src="../../.gitbook/assets/mcp-assistant-u04-20261212-pl.png" alt="Asystent ustawień · Gdzie jest dziennik wykonania niestandardowych reguł walidacji (Rule Execution Log)?" width="375"><figcaption><p>Asystent ustawień · Gdzie jest dziennik wykonania niestandardowych reguł walidacji (Rule Execution Log)?</p></figcaption></figure>

### Starszy konsultant · różnice w zamówieniu

> Gdzie sprawdzę tolerancje ilości i ceny jednostkowej przy dopasowaniu zamówień (PO Matching)? Nic nie zmieniaj.

Otwórz ustawienia typu dokumentu. Porównaj tolerancje ilości i ceny jednostkowej z dokumentem. Sprawdź jednostkę miary przed zmianą limitów.

<figure><img src="../../.gitbook/assets/mcp-assistant-s11-20261212-pl.png" alt="Asystent ustawień · Gdzie sprawdzę tolerancje ilości i ceny jednostkowej przy dopasowaniu zamówień (PO Matching)?" width="375"><figcaption><p>Asystent ustawień · Gdzie sprawdzę tolerancje ilości i ceny jednostkowej przy dopasowaniu zamówień (PO Matching)?</p></figcaption></figure>

### Administrator organizacji · zmiana odczytu kodów QR

> Zaproponuj wyłączenie odczytu kodów QR (QR_CODE_EXTRACTION). Pokaż zmianę do zatwierdzenia.

Poproś o pokazanie skutków wyłączenia odczytu kodów QR. Nazwa techniczna na zrzucie jest opcjonalna. Łącze otwiera ustawienie. Przycisk **Zastosuj** otwiera podgląd.

<figure><img src="../../.gitbook/assets/mcp-assistant-a02-20261212-pl.png" alt="Administrator organizacji · zmiana odczytu kodów QR" width="375"><figcaption><p>Administrator organizacji · zmiana odczytu kodów QR</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/mcp-assistant-confirm-20261212-pl.png" alt="Podgląd zmiany odczytu kodów QR dla całej organizacji" width="375"><figcaption><p>Podgląd zmiany odczytu kodów QR dla całej organizacji</p></figcaption></figure>

Sprawdź organizację i zmianę z **włączone na wyłączone**. Anulowanie pozostawi wartość bez zmian, jak w tym przykładzie. Potwierdź dopiero po weryfikacji i akceptacji zmiany. Odczytaj wartość ponownie i sprawdź czas na cofnięcie, jeśli ta opcja jest dostępna.

## Obejrzyj przykłady wideo

Zobacz [DocBits MCP w praktyce](video-examples/README.md): codzienna praca, administracja, planowanie Workflow oraz analizy Infor z wykresami i porannymi przeglądami.

## Segregowanie kolejki pracy

> *"Ile dokumentów czeka na walidację i jakiego są typu?"*

Używa `get_pending_documents_count`, `get_pending_tasks_detail`, `get_top_document_types`. Asystent podsumowuje zaległości i może zajrzeć do dowolnego dokumentu.

> *"Pokaż mi faktury, które dziś zakończyły się błędem, i powiedz, dlaczego."*

Używa `search_documents` / `query_document_dashboard` oraz `get_document_logs`, aby znaleźć dokumenty z błędem i wyjaśnić niepowodzenie na podstawie logów.

## Znajdowanie i sprawdzanie dokumentu

> *"Otwórz fakturę INV-2026-00231 i pokaż wyodrębnione pola oraz pozycje."*

Używa `get_document_by_name`, `get_extracted_fields`, `get_extracted_tables`. Asystent zwraca dane nagłówka i tabelę, a jeśli chcesz zobaczyć źródło, może pobrać obraz strony za pomocą `get_page_image`.

> *"Wyszukaj wszystkie dokumenty od dostawcy 'ACME GmbH' z zeszłego miesiąca powyżej 10 000 €."*

Używa `search_documents` / `query_document_dashboard` z filtrami po polach.

## Poprawianie i zatwierdzanie

> *"W dokumencie 84213 ustaw numer PO na 4500098123 i termin płatności na 2026-07-15, a następnie go zwaliduj."*

Używa `update_document_fields`, a potem `validate_document`. Asystent zgłasza wszelkie błędy walidacji, abyś mógł je poprawić.

> *"Zwaliduj i wyeksportuj dokument 84213 do ERP, ale najpierw pokaż mi podgląd eksportu."*

Używa `get_export_preview`, a po Twoim potwierdzeniu `validate_and_export`.

## Naprawa ekstrakcji tabeli

> *"W tabeli pozycji tego dokumentu dostawy brakuje dwóch wierszy — wyodrębnij ją ponownie za pomocą AI, ukryj kolumnę *Charges* i zachowaj to dla kolejnych dokumentów dostawy z tym układem."*

Używa `extract_table_ai`, aby ponownie uruchomić tabelę AI na dokumencie, `apply_ai_table_formatting`, aby ukryć kolumnę, oraz `save_table_training_rules`, aby zapisać wynik dla rozpoznanego układu; kolejny dokument dostawy z tym układem jest wyodrębniany w ten sam sposób. `get_extracted_tables` pokazuje końcową tabelę. Przydatne w dokumentach, w których ekstrakcja oparta na regułach pominęła wiersze.

## Analityka i raportowanie

> *"Przygotuj podsumowanie dla zarządu za ten miesiąc: trend wolumenu, wskaźnik touchless i 5 najczęstszych typów dokumentów."*

Używa `get_executive_summary`, `get_volume_trends`, `get_success_rates`, `get_top_document_types`. Świetne do szybkiej aktualizacji dla kierownictwa bez otwierania Dashboardu.

## E-fakturowanie (eDocs)

> *"Jakie formaty faktur elektronicznych mamy włączone i czy ten plik ZUGFeRD jest wyodrębniany poprawnie?"*

Używa `list_electronic_document_types` oraz `test_electronic_document`, a następnie `verify_electronic_documents`, aby potwierdzić wyodrębnione pola.

## Zmiany konfiguracji

> *"Włącz ekstrakcję kodów QR dla naszej organizacji i potwierdź, że preferencja jest ustawiona."*

Używa `set_preference` (które automatycznie czyści pamięć podręczną) oraz `get_preference` do potwierdzenia. Klucze dotyczące ekstrakcji dokumentów są wymienione w sekcji [Klucze preferencji](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#klucze-preferencji).

> *"Wyświetl nasze typy dokumentów i pokaż ustawienia pól dla 'Invoice'."*

Używa `list_document_types` oraz `get_field_settings`.

## Sprawdzanie ustawień i diagnozowanie problemów za pomocą MCP

Sprawdź listę narzędzi dostępnych dla połączenia. Zależy ona od wersji, uprawnień i włączonych modułów. Zrzuty ekranu pokazują, gdzie sprawdzić wyniki w DocBits. Każdą zmianę i jej cofnięcie potwierdź osobno.

### Które typy dokumentów ulegną zmianie?

> Pokaż bieżące ustawienia faktur korygujących i podgląd zmian. Poczekaj na moją zgodę.

![Typy dokumentów z osobnymi przełącznikami aktywacji i ekstrakcji](../../.gitbook/assets/doctypes-activation-20261207-pl.png)

Sprawdź wiersz i przełącznik. Jeśli bieżąca wartość się zmieniła, poproś o nowy podgląd.

| Zadanie|Narzędzia MCP |
| --- | --- |
| Znajdź ustawienie|`find_setting` wyszukuje ustawienia. `run_config_checks` sprawdza konfigurację. `search_docs` przeszukuje publiczną dokumentację. |
| Zmień jedną wartość|`apply_setting` wyświetla podgląd. Po zatwierdzeniu `confirm_setting_change` zapisuje wartość. `undo_setting_change` przywraca poprzednią wartość. |
| Zmień powiązane ustawienia|Sprawdź zakres za pomocą `preview_settings_action`. Potwierdź przez `confirm_settings_action`. Po uzyskaniu zgody cofnij zmianę za pomocą `undo_settings_action`. |

### Dlaczego brakuje importów?

> Porównaj błędy poczty i FTP. Nie pokazuj danych połączenia ani nie zmieniaj ustawień.

![Opcje importu FTP dotyczące wyboru plików i ponawiania prób](../../.gitbook/assets/import-ftp-wizard-options-20261207-pl.png)

Sprawdź wzorzec nazwy pliku i odstęp między próbami. Podsumowanie połączenia pomija ścieżki i wzorce.

| Zadanie|Narzędzia MCP |
| --- | --- |
| Sprawdź źródła|`read_import_email` wyświetla skrzynki pocztowe. `read_import_ftp` pokazuje stan FTP i nieudane próby. Porównaj je z ostatnim udanym importem. |

### Dlaczego oznaczono pole?

> Pokaż zapisane wyniki dla tej faktury. Przetestuj jedną regułę bez zapisywania zmian.

![Dziennik wykonania reguł z filtrami dokumentu i wyniku](../../.gitbook/assets/rule-execution-logs-page-20261207-pl.png)

W NOVA znajdź wykonanie po identyfikatorze dokumentu. Sama aktywność reguły nie dowodzi jej wykonania.

| Zadanie|Narzędzia MCP |
| --- | --- |
| Sprawdź wyniki|`list_validation_rules` wyświetla reguły dla typu dokumentu. `explain_document_rules` wyjaśnia zapisane wyniki. |
| Przetestuj regułę|Przekaż do `test_validation_rule` parametr `document_id` i dokładnie jeden z parametrów `rule_id` lub `rule`. Propozycje ulepszeń sprawdź osobno za pomocą `list_improvement_requests`. |

### Dlaczego nie dopasowano zamówienia?

> Sprawdź, czy zamówienie dotarło, i pokaż powtarzające się różnice dla dostawcy. Nie zmieniaj tolerancji.

![Ustawienia zamówień z tolerancjami ilości i ceny jednostkowej](../../.gitbook/assets/doc-type-settings-po-card-20261207-pl.png)

Przed rozważeniem większej tolerancji sprawdź jednostkę miary.

| Zadanie|Narzędzia MCP |
| --- | --- |
| Sprawdź import|`get_po_sync_status` wyszukuje dokładny numer zamówienia. `read_po_matching` pokazuje bieżące ustawienia dopasowania. |
| Znajdź wzorce|`touchless_get_po_match_patterns` wykorzystuje `supplier_key` do analizy przypadków, w których w ciągu ostatnich 90 dni użytkownicy ręcznie dopasowali pozycje po nieudanej próbie automatycznej. |

## Stan i diagnostyka

> *"Czy API DocBits i proces roboczy przetwarzania działają teraz poprawnie? Jako kto jestem połączony?"*

Używa `check_api_health`, `check_celery_health`, `get_current_user`.

---

## Wskazówki

- **Precyzyjnie wskaż dokument** — ID lub dokładna nazwa pliku działa najszybciej; w przeciwnym razie asystent najpierw wyszuka dokument.
- **Poproś o podgląd przed eksportem** — `get_export_preview` pokazuje podsumowanie pól nagłówka i dopasowanych pozycji, zanim `validate_and_export` rozpocznie eksport. To nie jest plik wysyłany do ERP.
- **Obowiązują uprawnienia** — asystent może zrobić tylko to, na co pozwala Twój użytkownik DocBits lub klucz API. Zatwierdzenia i eksporty respektują Twoją rolę i ACL.
- **Ostrożność na produkcji** — MCP działa na rzeczywistych danych. W środowiskach klienta/produkcyjnych preferuj akcje odczytu i podglądu oraz potwierdzaj przed zatwierdzeniem, eksportem lub usunięciem.
