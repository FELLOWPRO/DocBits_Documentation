# Która ścieżka ekstrakcji została użyta?

Na pytanie "Dlaczego ta tabela tak wygląda?" odpowiada ustalenie, *co* DocBits zrobił dla tego dokumentu: zapisane reguły, tabela AI, który poziom AI i w którym miejscu coś poszło nie tak. Ta strona to lista kontrolna, z której korzystają wsparcie i partnerzy przed zmianą jakiejkolwiek konfiguracji.

## 1. Spójrz na zakładki na ekranie walidacji

Otwórz dokument i spójrz na zakładki nad tabelą pozycji:

| Co widzisz | Ścieżka |
|---|---|
| Wiersze w zakładce **Wyodrębniona tabela** | Ścieżka oparta na regułach. Dostawca ma wytrenowaną tabelę; wiersze pochodzą z zapisanych reguł współrzędnych, a AI nie brało udziału (z wyjątkiem kolumn oznaczonych *Użyj sztucznej inteligencji*). |
| Wiersze w zakładce **Wyodrębniona tabela AI**, pole *Tagi* poniżej | Ścieżka AI. Żadne zapisane reguły nie pasowały; wiersze utworzyła ekstrakcja tabeli AI, używając poziomu AI organizacji albo poziomu ustawionego dla tego dostawcy w *Więcej ustawień* → *Supplier-Based AI Model*. |
| Zakładka **Wyodrębniona tabela AI** jest wyszarzona, podpowiedź *Tabela AI wyłączona: używana jest niestandardowo wytrenowana tabela.* | Ten dokument nie ma tabeli AI. Tabelę utworzyły zapisane reguły albo AI żadnej nie zwróciło. Podpowiedź jest w obu przypadkach taka sama; sprawdź wiersze w drugiej zakładce. |
| Brak jakichkolwiek zakładek tabeli | Oba ustawienia tabeli są wyłączone dla organizacji, nic nie wyodrębniło tabeli. |
| *Nie znaleziono pozycji wiersza* | Ścieżka została uruchomiona, ale nie znalazła wierszy (brak czytelnego tekstu, brak tabeli na stronie albo reguły nie pasowały do tego układu). |

Pola nagłówka mają własną ikonę źródła obok wartości. Tekst pojawia się po najechaniu na ikonę. Opisuje pole nagłówka, a nie tabelę.

| Tekst przy ikonie | Skąd pochodzi wartość |
|---|---|
| *Rozpoznany przez sztuczną inteligencję* | AI odczytało wartość z dokumentu. |
| *Znaleziono za pomocą wytrenowanej reguły* | DocBits nauczył się wartości z wcześniejszego dokumentu lub wyboru. |
| *Wyszkolona reguła* | Zapisana reguła ekstrakcji odczytała wartość z wytrenowanego miejsca. |
| *Pobrano z faktury elektronicznej* | Wartość pochodzi z danych XML lub EDI dokumentu, a nie z odczytu strony. |
| *Obliczone z innych pól* | DocBits obliczył wartość. |
| *Wypełniono z danych głównych* | Wartość pochodzi z danych głównych. Dokładniejszy tekst może wskazywać tabelę danych głównych lub informować, że wartość pochodzi z zamówienia. |
| *Nie zarejestrowano* | Dla tej wartości nie zapisano źródła. |

## 2. Sprawdź konfigurację dostawcy

* **Settings → Document Processing → Classification and Extraction → Model AI**: tabela pod selektorem wymienia każdego dostawcę z zapisanym modelem lub szkoleniem. Dostawca na tej liście z *danymi szkoleniowymi* ma zapisane reguły; *zresetowanie danych szkoleniowych* je usuwa.
* **Settings → Document Processing → OCR Settings**: opcje *Use E-Text if available* i *Use AI data for tables* zmieniają tekst, który widzi ekstrakcja. Dostawca może nadpisać E-Text w *Więcej ustawień* na ekranie walidacji.
* **Settings → Document Processing → Document Types → Table Columns**: flagi ukryta, wymagana i *Użyj sztucznej inteligencji*. Ukryta kolumna nigdy nie jest wypełniana; kolumnę *Użyj sztucznej inteligencji* wypełnia AI nawet u dostawców z regułami.

## 3. Odtwórz bez interfejsu (API / MCP)

Z dostępem do API lub MCP możesz zadać te same pytania programowo:

| Pytanie | Narzędzie |
|---|---|
| Co łącznie wyodrębnił DocBits? | `get_document(doc_id)`: status i kompletne `extracted_data` z polami nagłówka i tabelami. |
| Czy tę tabelę utworzyło AI? | `get_extracted_tables(doc_id)`: każda tabela ma pole `is_ai_table: true/false`. |
| Co dają reguły, a co daje AI? | `get_table_extraction_report(doc_id, mode="nonai")` i ponownie z `mode="ai"`; raport pokazuje skonfigurowaną strukturę, wyodrębnione wiersze i podgląd strony dla każdej ścieżki. Porównaj oba wyniki. |
| Który przebieg utworzył tabelę i z jakimi ustawieniami? | `extraction_evidence` w odpowiedzi `get_table_extraction_report(doc_id)`: `saved_document_runs` zawiera dane zapisane z dokumentem, `report_runs` przebiegi wykonane na potrzeby raportu, a `current_organization_policy` obecne ustawienie. Dla starszych dokumentów `historic_evidence_available` może mieć wartość `false`; zapisany przebieg jest wtedy nieznany. |
| Jak ogólnie wyodrębniane są tabele tego dostawcy? | `get_table_extraction_report(supplier_number="…", scope="supplier")`, bez `doc_id`: przegląd dokumentów dostawcy, który można ograniczyć przez `start_date`, `end_date` i `limit`. |
| Które kolumny są skonfigurowane i z jakimi flagami? | `get_table_config(doc_type)` |
| Czy poziom AI ma znaczenie? | `compare_table_extraction_models(supplier_number, doc_id)` uruchamia Full, Fast i Nexus na tym samym dokumencie dostawcy. Nic nie jest zapisywane; wywołania AI są płatne. |
| Powtórz ekstrakcję na tym dokumencie | `extract_table_ai(doc_id)` (AI) albo `restart_document(doc_id)` (cały potok). |
| Co potok zapisał w logach dla tego dokumentu? | `get_document_logs(doc_id)` |

Narzędzia DocBits MCP są opisane na stronie [DocBits MCP](../../../advanced-functions-and-tools/docbits-mcp/README.md).

## 4. Przeczytaj logi

Otwórz **Ustawienia → System i administracja**. W zależności od Twojego DocBits menu pokazuje jedną z dwóch stron:

* **Rejestrowanie aktywności** pokazuje zdarzenia usług DocBits. Filtruj po nazwie pliku lub ID dokumentu w polu *Przeszukaj dzienniki* i użyj filtra *Praca*.
* **Aktywność i audyt** zastępuje Rejestrowanie aktywności. Na karcie *System* sekcja *Problemy z dokumentami* pokazuje, co poszło nie tak i z którym dokumentem. Ta strona nie ma wyszukiwania w logach ani filtra usług.

Jeśli masz skonfigurowane połączenie DocBits MCP, `get_document_logs(doc_id, hours=24, services="api-celery,extraction-service")` zwraca wiersze logów tych usług, niezależnie od tego, którą stronę pokazuje Twoje menu. Bez `hours` sięga tylko godzinę wstecz; maksimum to 168.

W przypadku pytania o tabelę:

* Kroki dokumentu działają w `api-celery`, ekstrakcja tabeli w `extraction-service`, a rozpoznawanie tekstu w usługach, których nazwa zaczyna się od `ocr`. Jeśli patrzysz tylko na usługę `api`, nie zobaczysz ich. Filtr *Praca* pokazuje tylko usługi, które w ciągu ostatnich 30 dni zapisały coś dla Twojej organizacji.
* Normalny przebieg zapisuje kolejno: dokument odebrany → OCR / E-Text → klasyfikacja → ekstrakcja pól → ekstrakcja tabeli (wyszukanie reguł, a gdy żadne nie pasują, AI) → walidacja → zmiana statusu. Krok, którego brakuje lub który zgłasza błąd, to ten, któremu trzeba się przyjrzeć.

## 5. Zdecyduj: konfiguracja, dane czy błąd

| Objaw | Najbardziej prawdopodobne | Następny krok |
|---|---|---|
| Tabela poprawna u dostawcy A, błędna u dostawcy B, ten sam typ dokumentu | Kwestia układu: układ B nie ma reguł albo ma stare reguły, które już do niego nie pasują | Wytrenuj raz tabelę dostawcy B (albo usuń reguły B, aby przejęło AI). |
| Tabela błędna u każdego dostawcy od pewnej daty | Zmieniono ustawienie organizacji (poziom AI, ekstrakcja strukturalna, Vision, kolumny tabeli) | Porównaj ustawienia z datą zmiany; uruchom ponownie jeden dokument, aby potwierdzić. |
| Ten sam dokument: ścieżka reguł pusta, ścieżka AI poprawna | Reguły nie pasują do tego wariantu układu | Wytrenuj ponownie z tym dokumentem albo usuń reguły. |
| Ten sam dokument: obie ścieżki puste | Brak czytelnego tekstu (skan bez tekstu OCR, PDF zawierający tylko obraz) | Widok OCR na ekranie walidacji; włącz E-Text, jeśli PDF ma warstwę tekstową; spróbuj innej wersji OCR. |
| Jedna kolumna błędna w każdym wierszu, reszta w porządku | Mapowanie kolumn lub flaga *Użyj sztucznej inteligencji* | Ustawienia Kolumny tabeli; zmapuj ponownie w szkoleniu tabeli. |
| Brakuje wierszy przy podziale stron lub po sumie częściowej | Układ, za którym AI lub reguły nie podążyły | Wytrenuj tabelę na dokumencie wielostronicowym; dodaj tag, na przykład *"tabela jest kontynuowana na stronie 2"*. |
| Brak kroku ekstrakcji w logach, dokument utknął w statusie *running* | Infrastruktura (zaległości workerów), nie konfiguracja | Sprawdź oczekujące zadania (`get_pending_tasks_detail` przez MCP) i skontaktuj się ze wsparciem, podając ID dokumentu. |

## Co wysłać do wsparcia

* ID dokumentu i organizację
* Która zakładka zawiera wiersze (Wyodrębniona tabela / Wyodrębniona tabela AI / żadna) oraz używany poziom AI
* Czy dostawca ma zapisane reguły i kiedy zostały ostatnio zapisane
* Jeden przykładowy dokument, na którym działa, i jeden, na którym nie działa, jeśli masz oba

## Powiązane strony

* [Rozwiązywanie problemów z ekstrakcją tabeli](table-extraction-troubleshoot.md): jakość ekstrakcji, OCR, E-Text, komunikaty na tabeli
* [Szkolenie pól linii / Szkolenie tabeli](../../../administration-and-setup/setup/document-training/training-line-fields-table-training/README.md)
* [Tabela AI](../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [Rejestrowanie aktywności](../../../administration-and-setup/settings/log-settings/README.md)

**Jaką metodą odczytano wartość?** · [Diagnostyka](../../../practice/50-cases.md#set-6)
