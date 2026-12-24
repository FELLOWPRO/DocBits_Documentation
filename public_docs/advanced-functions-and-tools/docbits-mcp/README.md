# DocBits MCP

Stanowisko nie nadaje uprawnień. Potrzebujesz dostępu do ustawień i włączonego asystenta. W dokumencie asystent walidacji wyjaśnia blokujące pola. MCP korzysta z uprawnień połączonego konta.

[Przykłady](examples.md) · [50 przykładów według zadania](../../practice/50-cases.md) · [Asystent ustawień](../../administration-and-setup/settings/settings-assistant/README.md)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/docbits-mcp-admin/v1/pl.mp4" %}

DocBits udostępnia serwer **Model Context Protocol (MCP)**, który pozwala asystentom AI pracować z Twoimi dokumentami, ekstrakcją, wyszukiwaniem, analityką i konfiguracją — bezpośrednio z czatu lub sesji programistycznej. Połączyć się może dowolny klient zgodny z MCP: **Claude Code**, **Claude Desktop**, **Google Gemini CLI**, **OpenAI Codex** lub dowolna niestandardowa integracja.

Serwer jest zamontowany w API DocBits pod adresem `/v3/mcp` i obejmuje zakresem Twoją organizację — każde wywołanie jest wykonywane z uprawnieniami użytkownika (lub klucza API), który nawiązał połączenie.

{% hint style="info" %}
**Endpoint — użyj swojego regionu (EU lub US):**

- Produkcja (EU) — `https://eu.api.docbits.com/v3/mcp`
- Produkcja (US) — `https://us.api.docbits.com/v3/mcp`

Pełną macierz hostów oraz sposób logowania przez OAuth znajdziesz w artykule [Konfiguracja](setup-and-configuration.md).
{% endhint %}

## Co możesz zrobić?

Dzięki DocBits MCP asystent może w Twoim imieniu:

- **Znajdować i czytać dokumenty** — wyświetlać listę, wyszukiwać (pełnotekstowo i po polach), otwierać dokument, odczytywać jego status, logi, obrazy stron i podgląd eksportu
- **Pracować na wyodrębnionych danych** — odczytywać wyodrębnione pola i tabele, poprawiać wartości pól, wyodrębniać tabele za pomocą AI, walidować, zatwierdzać i eksportować do Twojego ERP
- **Odpytywać pulpit** — uruchamiać zapytania do pulpitu w języku naturalnym i sprawdzać możliwości wyszukiwania
- **Pobierać analitykę** — podsumowania dla zarządu, wskaźniki powodzenia, trendy wolumenu, najczęstsze typy dokumentów i szczegóły oczekujących zadań
- **Obsługiwać e-faktury (eDocs)** — wyświetlać typy dokumentów elektronicznych, testować i weryfikować e-dokumenty, zarządzać niestandardowymi atrybutami ekstrakcji
- **Odczytywać i zmieniać konfigurację** — preferencje organizacji, typy dokumentów, ustawienia pól, użytkowników i pamięć podręczną
- **Sprawdzać stan** — kondycja API i Celery, bieżący użytkownik i informacje o API

## Przegląd narzędzi

DocBits MCP grupuje znacznie ponad sto narzędzi w poniższych kategoriach (dokładna liczba rośnie z każdym wydaniem; Twój asystent wyświetla aktualny zestaw). Większość odpowiada istniejącym endpointom REST DocBits — szczegóły żądań i odpowiedzi znajdziesz w [Referencji API](../../README.md). Asystent automatycznie wybiera właściwe narzędzie na podstawie Twojej prośby; tabele stanowią mapę dostępnych możliwości.

**Działanie** pokazuje, czy narzędzie tylko odczytuje dane (*Odczyt*), czy może coś zmienić (*Zapis*). Narzędzia zapisujące zmieniają dokumenty, ustawienia lub reguły organizacji albo uruchamiają przetwarzanie. **Główne parametry** zawiera najważniejsze parametry; `*` oznacza parametr wymagany.

### Dokumenty i przetwarzanie

| Narzędzie | Opis | Działanie | Główne parametry |
| --- | --- | --- | --- |
| `list_documents` | Wyświetla dokumenty organizacji (z możliwością filtrowania) | Odczyt | `limit`, `skip` |
| `get_document`<br>`get_document_by_name` | Otwiera dokument według ID lub nazwy pliku | Odczyt<br>Odczyt | `doc_id`\*<br>`name`\* |
| `upload_document` | Przesyła nowy dokument do przetworzenia | Zapis | `file_content_base64`, `file_name`, `doc_type`, `source` |
| `get_document_status` | Bieżący status dokumentu w potoku | Odczyt | `doc_id`\* |
| `get_document_logs` | Wpisy logu przetwarzania dokumentu | Odczyt | `doc_id`\*, `hours`, `services`, `log_level`, `limit` |
| `query_org_logs` | Przegląda stronami logi usług organizacji | Odczyt | `page` |
| `restart_document` | Ponownie uruchamia potok przetwarzania | Zapis | `doc_id`\* |
| `delete_document` | Usuwa dokument | Zapis | `doc_id`\* |
| `get_pending_documents_count` | Ile dokumentów czeka na walidację | Odczyt | – |

### Ekstrakcja i walidacja

| Narzędzie | Opis | Działanie | Główne parametry |
| --- | --- | --- | --- |
| `get_extracted_fields`<br>`get_document_fields` | Odczytuje wyodrębnione pola nagłówka | Odczyt<br>Odczyt | `doc_id`\*<br>`doc_id`\* |
| `get_document_for_validation`<br>`get_next_document` | Otwiera dokument tak, jak robi to ekran walidacji; pobiera kolejny z kolejki | Odczyt<br>Odczyt | `doc_id`\*<br>`current_doc_id`\*, `status`, `doc_type` |
| `get_page_image` | Obraz strony do kontroli wizualnej | Odczyt | `doc_id`\*, `page` |
| `update_document_fields` | Poprawia lub ustawia wartości pól | Zapis | `doc_id`\*, `fields`\*, `tables` |
| `validate_document` | Uruchamia reguły walidacji pól | Zapis | `doc_id`\* |
| `approve_document` | Zatwierdza zwalidowany dokument | Zapis | `doc_id`\*, `notes` |
| `validate_and_export` | Waliduje, a następnie eksportuje do ERP | Zapis | `doc_id`\*, `ignore_field_validation_errors`, `status_after_export` |
| `get_export_preview` | Podsumowanie pól nagłówka i dopasowanych pozycji przed eksportem; to nie jest plik wysyłany do ERP | Odczyt | `doc_id`\* |

### Ekstrakcja tabel

Wszystko, co ekran walidacji i ustawienia kolumn tabeli potrafią zrobić z tabelami pozycji. Narzędzia konfiguracyjne zmieniają typy dokumentów organizacji; narzędzia ekstrakcji i korekty działają na jednym dokumencie; narzędzia reguł zapisują to, czego DocBits nauczył się dla rozpoznanego układu.

#### Konfiguracja

| Narzędzie | Opis | Działanie | Główne parametry |
| --- | --- | --- | --- |
| `list_tables` | Wszystkie tabele pozycji organizacji, w tym odziedziczone tabele domyślne | Odczyt | – |
| `get_table_config` | Kolumny typu dokumentu z flagami Jest wymagane / Tylko do czytania / Ukryty / Użyj sztucznej inteligencji | Odczyt | `doc_type`\* |
| `create_table` | Dodaje drugą tabelę pozycji do typu dokumentu | Zapis | `doc_type_name`\*, `table_name`\* |
| `delete_table` | Usuwa tabelę pozycji wraz z kolumnami z typu dokumentu; tabel domyślnych nie można usunąć | Zapis | `table_id`\* |
| `add_table_column` | Dodaje kolumnę do tabeli | Zapis | `table_name`\*, `column_name`\*, `title`\*, `column_type`, `is_required`, `is_hidden` |
| `delete_table_column` | Usuwa kolumnę z tabeli | Zapis | `column_id`\* |
| `set_ai_table_config` | Włącza lub wyłącza ekstrakcję tabel i ekstrakcję tabel AI dla organizacji oraz ustawia tryb wizyjny (`off`, `vision`, `hybrid`, `auto`) | Zapis | `enabled`, `use_vision`, `vision_mode` |

#### Ekstrakcja

| Narzędzie | Opis | Działanie | Główne parametry |
| --- | --- | --- | --- |
| `extract_table_ai` | Uruchamia ekstrakcję tabel AI na dokumencie (tekst lub obraz) | Zapis | `doc_id`\*, `table_name` |
| `extract_table_only` | Wyodrębnia tabelę bez dotykania pól nagłówka (reguły lub AI) | Zapis | `doc_id`\*, `mode`, `table_name` |
| `extract_table_nonai` | Ekstrakcja oparta na regułach ze współrzędnych, które przekażesz — pierwszy krok trenowania tabeli przez API | Zapis | `doc_id`\*, `table_extraction_data`\*, `table_name` |
| `get_extracted_tables` | Odczytuje wyodrębnione tabele pozycji | Odczyt | `doc_id`\*, `table_name` |

#### Korekta

| Narzędzie | Opis | Działanie | Główne parametry |
| --- | --- | --- | --- |
| `preview_ai_table_formatting` | Pokazuje, co zmiana formatowania zrobiłaby z tabelą AI, bez zapisywania dokumentu ani reguły | Odczyt | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_ai_table_formatting` | Zmienia format tabeli AI: dodaje instrukcje AI, przemapowuje lub ukrywa kolumny | Zapis | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_table_feedback` | Stosuje korektę użytkownika do tabeli AI lub tabeli opartej na regułach | Zapis | `doc_id`\*, `table`\*, `mode`, `table_name`, `feedback`, `ai_tags` |
| `remap_table_columns` | Zmienia, która wyodrębniona kolumna zasila którą skonfigurowaną kolumnę; tylko dla tabel opartych na regułach | Zapis | `doc_id`\*, `data`\*, `table_name`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |

#### Reguły

| Narzędzie | Opis | Działanie | Główne parametry |
| --- | --- | --- | --- |
| `list_table_rules` | Wszystkie zapisane reguły tabeli, które dotyczą dokumentu | Odczyt | `doc_id`\* |
| `save_table_rules` | Zapisuje reguły współrzędnych z `extract_table_nonai` dla rozpoznanego układu | Zapis | `doc_id`\*, `tables`\*, `doc_type`\* |
| `save_table_training_rules` | Zapisuje końcową, poprawioną tabelę jako regułę, aby kolejny dokument o tym układzie był wyodrębniany tak samo | Zapis | `doc_id`\*, `table`\*, `doc_type` |
| `delete_table_training_rules` | Usuwa zapisane reguły układu dokumentu; dla kolejnego dokumentu z tym układem ponownie używane jest AI | Zapis | `doc_id`\* |

#### Raport

| Narzędzie | Opis | Działanie | Główne parametry |
| --- | --- | --- | --- |
| `get_table_extraction_report` | Jak wyodrębniono tabelę jednego dokumentu lub tabele jednego dostawcy (reguły, AI, model), wraz z podglądem | Odczyt | `doc_id`, `supplier_number`, `scope`, `mode`, `start_date` |
| `list_table_report_suppliers` | Dostawcy, dla których można uruchomić raport | Odczyt | `limit`, `include_configuration` |
| `explain_table_extraction` | Wyjaśnia, skąd tabela AI dokumentu ma swoje wartości: konfiguracja, przebieg, mapowanie kolumn i zalecenia | Odczyt | `doc_id`\*, `table_name`, `language` |
| `compare_table_extraction_models` | Wyodrębnia jeden dokument dostawcy na poziomach Full, Fast i Nexus i porównuje tabele; nic nie jest zapisywane, wywołania AI są płatne | Odczyt | `supplier_number`\*, `doc_id`, `table_name`, `page` |

### Wyszukiwanie i pulpit

| Narzędzie | Opis | Działanie | Główne parametry |
| --- | --- | --- | --- |
| `search_documents`<br>`search_documents_by_name` | Wyszukiwanie pełnotekstowe i po nazwie pliku | Odczyt<br>Odczyt | `keyword`, `limit`, `raw_query`, `is_fulltext`<br>`name`\*, `limit` |
| `query_document_dashboard` | Zapytanie do pulpitu w języku naturalnym | Odczyt | `order_by_field`, `search`, `doc_type`, `limit` |
| `explain_document_dashboard_query` | Pokazuje, jak zapytanie zostało zinterpretowane | Odczyt | `order_by_field`, `search`, `doc_type` |
| `get_search_capabilities` | Które funkcje wyszukiwania są włączone w organizacji | Odczyt | – |
| `diagnose_document_search` | Dlaczego dokument pojawia się lub nie pojawia się dla danego wyszukiwania — klasyczne i pełnotekstowe obok siebie | Odczyt | `doc_id`\*, `raw_query`\*, `expected_org_id`\* |
| `inspect_document_search_index` | Czy dokument znajduje się w indeksach dokumentów, tekstu i wektorów oraz kiedy każdy z nich został zapisany | Odczyt | `doc_id`\*, `expected_org_id`\* |
| `get_dashboard_columns` | Odczytuje kolumny wyświetlane na pulpicie dokumentów | Odczyt | `dashboard_type`, `doc_type` |

### Touchless Intelligence

Dlaczego dokumenty wymagają udziału człowieka i co zmienić, aby wymagało go mniej z nich. Wszystkie narzędzia tutaj są tylko do odczytu, z wyjątkiem `touchless_apply_change`, które zapisuje dokładnie jedną zmianę ustawienia, wcześniej wyświetloną w podglądzie.

| Narzędzie | Opis | Działanie | Główne parametry |
| --- | --- | --- | --- |
| `touchless_get_summary` | Karta wyników touchless organizacji: ile dokumentów przeszło bez ingerencji, według okresu i segmentu | Odczyt | `period`, `doc_type` |
| `touchless_list_segments` | Wartości, według których możesz segmentować liczby (dostawca, typ dokumentu, …) | Odczyt | `field`, `period`, `doc_type` |
| `touchless_rank_supplier_opportunities` | Dostawcy uszeregowani według tego, ile pracy ręcznej powodują | Odczyt | `period`, `limit`, `offset`, `order_by_field` |
| `touchless_diagnose_supplier` | Dlaczego dokumenty jednego dostawcy zatrzymują się u człowieka | Odczyt | `supplier_key`\*, `period`, `window` |
| `touchless_get_issue_cluster` | Jeden powtarzający się problem i dokumenty, których dotknął | Odczyt | `issue_signature`\*, `window`, `limit`, `offset` |
| `touchless_get_document_trace` | Pełna historia touchless jednego dokumentu | Odczyt | `doc_id`\* |
| `touchless_explain_pipeline` | Gdzie w potoku zatrzymał się dokument lub klaster | Odczyt | dokładnie jeden z `doc_id`, `issue_signature`; `window` |
| `touchless_explain_po_match`<br>`touchless_get_po_match_evidence` | Dlaczego dopasowanie PO się powiodło lub nie, wraz z zestawem reguł i obliczeniami tolerancji | Odczyt<br>Odczyt | dokładnie jeden z `doc_id`, `issue_signature`; `window`<br>`issue_signature`\*, `window` |
| `touchless_get_recommendations` | Co zmienić, a nie tylko co poszło nie tak | Odczyt | `supplier_key`, `window` |
| `touchless_list_change_proposals` | Zmiany ustawień, które zwiększyłyby wskaźnik touchless, wraz z oczekiwanym wzrostem | Odczyt | `issue_signature`, `window`, `min_lift_pp` |
| `touchless_preview_change` | Próbne uruchomienie jednej propozycji: nic nie jest zapisywane | Odczyt | `proposal_id`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_apply_change` | Stosuje jedną wyświetloną w podglądzie propozycję w organizacji | Zapis | `proposal_id`\*, `preview_token`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_verify_change` | Ile okazała się warta wprowadzona zmiana | Odczyt | `change_id`\*, `window` |

Cały cykl, od znalezienia problemu do sprawdzenia zastosowanej zmiany, opisuje strona [Touchless MCP](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-mcp.md).

### Analityka i BI

| Narzędzie | Opis | Działanie | Główne parametry |
| --- | --- | --- | --- |
| `get_executive_summary` | Najważniejsze KPI organizacji | Odczyt | `period` |
| `get_success_rates` | Wskaźniki touchless / straight-through | Odczyt | `period` |
| `get_volume_trends` | Wolumen dokumentów w czasie | Odczyt | `period`, `step` |
| `get_top_document_types` | Najczęstsze typy dokumentów | Odczyt | `period` |
| `get_pending_tasks_detail` | Szczegóły zaległej pracy | Odczyt | `max_age_hours` |

### Dokumenty elektroniczne (e-faktury)

| Narzędzie | Opis | Działanie | Główne parametry |
| --- | --- | --- | --- |
| `list_electronic_document_types` | Obsługiwane formaty e-faktur (ZUGFeRD, XRechnung, Factur-X, UBL, …) | Odczyt | – |
| `test_electronic_document` | Klasyfikuje i wyodrębnia przykładowy e-dokument | Odczyt | `file_content_base64`, `file_name`, `doc_type` |
| `verify_electronic_documents`<br>`validate_all_edocs` | Weryfikuje ekstrakcję e-dokumentów | Zapis<br>Odczyt | `limit`, `fixture_filter`, `pdf_only`<br>`fixture_filter`, `limit` |
| `list_edoc_custom_attributes`<br>`create_edoc_custom_attribute` | Zarządza niestandardowymi atrybutami ekstrakcji | Odczyt<br>Zapis | `electronic_document_type`\*, `doc_type_key`<br>`electronic_document_type`\*, `attribute_name`\*, `attribute_value`\*, `doc_type_key` |

### Dane podstawowe

| Narzędzie | Opis | Działanie | Główne parametry |
| --- | --- | --- | --- |
| `get_supplier_invoice` | Odczytuje zapisane dane faktury dostawcy (BOD) według faktury, dostawcy lub dokumentu | Odczyt | dokładnie jeden z `invoice_id`, `supplier_id`, `document_id` |

### Konfiguracja, administracja i stan

| Narzędzie | Opis | Działanie | Główne parametry |
| --- | --- | --- | --- |
| `get_preferences`<br>`get_preference`<br>`set_preference` | Odczytuje i zmienia preferencje organizacji | Odczyt<br>Odczyt<br>Zapis | –<br>`key`\*<br>`key`\*, `value`\* |
| `list_document_types`<br>`get_field_settings` | Sprawdza konfigurację typów dokumentów i pól | Odczyt<br>Odczyt | –<br>`doc_type`\*, `profile` |
| `list_users` | Wyświetla użytkowników organizacji | Odczyt | – |
| `clear_org_cache` | Czyści pamięć podręczną konfiguracji | Zapis | – |
| `check_api_health`<br>`check_celery_health` | Stan usług | Odczyt<br>Odczyt | –<br>– |
| `get_current_user`<br>`get_api_info` | Tożsamość i metadane API | Odczyt<br>Odczyt | –<br>– |

Klucze dotyczące ekstrakcji dokumentów są wymienione w sekcji [Klucze preferencji](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#klucze-preferencji).

## Następne kroki

- [**Konfiguracja**](setup-and-configuration.md) — połącz Claude Code, Gemini CLI lub Codex (przez logowanie lub klucz API)
- [**Przykłady**](examples.md) — rzeczywiste zadania, o które klienci proszą asystenta
- [**Dokumenty elektroniczne (eDocs)**](../edocs-mcp/README.md) — szczegółowe omówienie narzędzi eDoc: sprawdzanie i testowanie przetwarzania e-faktur oraz zarządzanie niestandardowymi regułami ekstrakcji i podglądu (ten sam endpoint, to samo logowanie)
- [**Przepływy pracy i karty (DocFlow)**](docflow-mcp/README.md) — zarządzanie zaawansowanymi przepływami pracy i kartami partnerskimi

{% hint style="info" %}
**Jeden MCP do wszystkiego.** Narzędzia eDoc oraz **Przepływy pracy i karty (DocFlow)** działają na **tym samym** endpoincie `api.docbits.com/v3/mcp` z tym samym logowaniem DocBits. Narzędzia DocFlow pojawiają się tam z prefiksem `docflow_` (na przykład `docflow_list_workflows`); strona DocFlow opisuje je pod ich nazwami bez prefiksu. Bezpośrednie połączenie z hostem DocFlow nadal jest możliwe, ale nie jest już konieczne.
{% endhint %}

[Konfigurowanie DocBits przez Claude lub Codex](configuration-with-claude-or-codex.md): połączenie, prompty, podglądy, wersjonowane zmiany, kontrole i cofnięcie.
