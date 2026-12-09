# Import i eksport danych przez API DocBits

Używaj API DocBits do importowania danych podstawowych i pobierania danych przetworzonych dokumentów po otrzymaniu powiadomienia. Twoja integracja wysyła żądania API i przekazuje wyniki do systemu docelowego. Interaktywna dokumentacja Swagger API opisuje operacje dostępne w Twoim środowisku DocBits.

## Lista kontrolna administratora i integratora <a id="admin-and-integrator-checklist"></a>

**Administrator DocBits**

- Określ środowisko produkcyjne lub Sandbox, organizację i ewentualną podorganizację, typy dokumentów oraz zbiory danych podstawowych objęte zakresem. Przygotuj dedykowany klucz API z wymaganym dostępem do dokumentów i danych podstawowych i przekaż go zatwierdzonym bezpiecznym kanałem. Zaplanuj odpowiedzialność, rotację i unieważnianie.
- Uzgodnij kontrakt webhooka i endpoint odbierający, w tym uwierzytelnianie, payload, zdarzenie wyzwalające i obsługę błędów. Najpierw testuj na danych nieprodukcyjnych. Skonfiguruj wyłącznie integrację wymaganą dla uzgodnionego przepływu.
- Określ wymagany plik oryginalny lub przetworzony i załączniki, mapowanie do systemu odbierającego oraz osoby monitorujące i rozwiązujące błędy.

**Integrator klienta**

- Przechowuj klucz bezpiecznie; ogranicz jego użycie i unikaj zapisywania danych uwierzytelniających lub treści dokumentów w logach. Potwierdź łączność i dostęp do zamierzonej organizacji i podorganizacji.
- Zaimplementuj odbiornik, wywołania API, mapowanie, dalsze przesyłanie, obsługę duplikatów, monitorowanie błędów i odzyskiwanie. Zapisuj identyfikatory dokumentów i wyniki przesyłania na potrzeby uzgadniania danych.
- Zweryfikuj uzgodniony wyzwalacz i payload w środowisku testowym, a następnie przetestuj przesyłanie dokumentów, status, pobieranie, dostęp do plików, import danych podstawowych, odczyt kontrolny i przesyłanie do miejsca docelowego na reprezentatywnych rekordach.

![Odpowiedzialność za konfigurację integracji API DocBits](../../.gitbook/assets/api-integration-setup-pl.png)

## Zanim zaczniesz <a id="before-you-start"></a>

1. Uzyskaj od administratora DocBits bazowy adres URL API, adres URL Swagger/OpenAPI, [klucz API](../../administration-and-setup/settings/global-settings/integration/api-key-management.md) oraz identyfikator organizacji dla swojego **środowiska testowego**. Używaj tego samego środowiska i organizacji dla webhooka oraz żądań API.
2. Przyznaj kontu integracji dostęp do odpowiednich dokumentów i danych podstawowych. Przechowuj klucz w menedżerze sekretów; nie umieszczaj go w kodzie źródłowym, na zrzutach ekranu ani w logach.
3. Otwórz [produkcyjny Swagger](https://api.docbits.com/docs), wybierz **Authorize**, wpisz sam klucz API w `X-API-KEY` bez prefiksu `Bearer` i sprawdź parametry oraz odpowiedzi każdej operacji. Przykłady API DocBits używają nagłówka `X-API-KEY`. Jeśli operacja lub pole różni się od poniższych przykładów, pierwszeństwo ma kontrakt Swagger wdrożony w Twoim środowisku.
4. Uzgodnij z osobą kontaktową DocBits adres docelowy webhooka i dokładny kontrakt powiadomienia. Przed wdrożeniem odbiornika potwierdź wyzwalanie dla statusu finished, uwierzytelnianie przychodzącego powiadomienia, pole identyfikatora dokumentu oraz oczekiwaną odpowiedź i obsługę błędów.

Poniższe przykłady używają `DOCBITS_API_BASE_URL`, `DOCBITS_API_KEY` i `DOCBITS_ORG_ID` jako zmiennych środowiskowych oraz `DOC_ID` jako identyfikatora otrzymanego w powiadomieniu. Ustaw wartości właściwe dla swojego środowiska. Bazowy adres URL musi zawierać ewentualny prefiks ścieżki specyficzny dla środowiska; nie dodawaj końcowego ukośnika.

Dla produkcji bazowy adres API to `https://api.docbits.com/prod-api`; [produkcyjny kontrakt OpenAPI](https://api.docbits.com/prod-api/openapi.json) opisuje dostępne operacje. Dla pozostałych środowisk używaj adresu podanego przez administratora. Swagger jest interaktywny: **Try it out** włącza edycję, a **Execute** wysyła rzeczywiste żądanie do wybranego środowiska.

Aby potwierdzić łączność i uprawnienia wywołaniem tylko do odczytu:

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/document_type/get_document_types" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Pomyślna odpowiedź zawiera `success: true` i tablicę `data` z typami dokumentów; sprawdź zwrócone typy i treść odpowiedzi. Samo udane połączenie nie potwierdza dostępu do każdego zbioru danych lub dokumentu.

## Znajdź operację

Poniższe ścieżki są względne wobec bazowego adresu API. Dostęp do zbiorów danych i dokumentów zależy od organizacji i uprawnień.

| Metoda i ścieżka | Wymagane dane wejściowe | Zastosowanie |
| --- | --- | --- |
| `GET /document_type/get_document_types` | Uwierzytelniony klucz | [Przetestuj połączenie](#before-you-start) i wyświetl typy. |
| `POST /document/process_documents` | Formularz: `org_id`, `files` | [Prześlij](#upload-a-document-and-check-its-status) co najmniej jeden plik. |
| `GET /document/status/by-id/{doc_id}` | Ścieżka `doc_id`, zapytanie `org_id` | [Sprawdź status](#upload-a-document-and-check-its-status). |
| `GET /document/by-id/{doc_id}` | Ścieżka `doc_id`, zapytanie `org_id` | [Pobierz wyodrębnione dane](#export-receive-a-notification-and-retrieve-a-document). |
| `GET /master_data_lookup/get_dataset_types` | Uwierzytelniony klucz | [Wyświetl zbiory danych](#import-send-supplier-and-purchase-order-data). |
| `GET /master_data_lookup/get_dataset_fields` | Zapytanie `dataset_name` | [Sprawdź pola](#import-send-supplier-and-purchase-order-data). |
| `POST /master_data_lookup/import_data` | Formularz `data_type` i CSV w `file` lub `csv_data` | [Importuj dane podstawowe](#import-send-supplier-and-purchase-order-data). |
| `GET /master_data_lookup/get_data` | Zapytanie `data_type` | [Odczytaj stronę](#read-back-and-reconcile). |
| `GET /master_data_lookup/download_csv` | Zapytanie `data_type`, ustaw `delimiter` | [Pobierz CSV](#read-back-and-reconcile). |
| `GET /resource/document/{doc_id}/{filename}` | Ścieżka `doc_id`, `filename`; zapytanie `token` do uwierzytelnienia | [Pobierz plik](#export-receive-a-notification-and-retrieve-a-document). |

## Prześlij dokument i sprawdź jego status <a id="upload-a-document-and-check-its-status"></a>

Przesyłanie dokumentu to osobny przepływ przychodzący. Wyślij żądanie multipart z zatwierdzonym testowym PDF `invoice.pdf`. Powtórz `files` dla dodatkowych plików. `org_id` i `files` są wymagane; opcjonalny `sub_org_id` musi należeć do organizacji.

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/document/process_documents" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "org_id=$DOCBITS_ORG_ID" \
  -F "files=@invoice.pdf;type=application/pdf"
```

Odpowiedź jest listą wyników dla poszczególnych plików; zapisz każdy zwrócony `doc_id` i sprawdź każdy wynik pod kątem błędów. Zwrócony identyfikator oznacza przesłany dokument; nie oznacza zakończenia przetwarzania lub eksportu. Przy ponawianiu `X-Idempotency-Key` zapewnia ochronę przed duplikatami typu **best-effort**, a nie gwarancję exactly-once: kontrakt OpenAPI opisuje implementację opartą na Redis, która przepuszcza żądania, gdy kontrola jest niedostępna. Śledź przesłania i badaj niepewne wyniki przed ponownym wysłaniem.

Aby sprawdzić znany identyfikator bez pobierania pełnej ekstrakcji:

```bash
curl --fail-with-body --get \
  "$DOCBITS_API_BASE_URL/document/status/by-id/$DOC_ID" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Skrócona pomyślna odpowiedź ma taką strukturę; rzeczywisty status i nazwa pliku zależą od dokumentu:

```json
{"success": true, "status": "<status>", "name": "<filename>", "is_locked": false}
```

Brakujący dokument może zwrócić `{"success": false, "message": "No record found"}`. Sprawdź treść odpowiedzi i status HTTP. Odpytuj tylko z uzgodnioną częstotliwością, a po błędzie lub przekroczeniu czasu przerwij albo eskaluj problem. Nie zmieniaj statusu dokumentu na finished jako potwierdzenia odbioru.

## Eksport: odbierz powiadomienie i pobierz dokument <a id="export-receive-a-notification-and-retrieve-a-document"></a>

![Powiadomienie webhook i pobieranie dokumentu](../../.gitbook/assets/api-integration-export-pl.png)

**Rozróżniaj dwa przepływy webhooków.** Skonfigurowany webhook eksportu DocBits może wysyłać przekształcone dane dokumentu jako JSON podczas eksportu; nie jest automatycznie powiadomieniem o statusie finished zawierającym tylko identyfikator. Może wykonać się przed końcowym statusem finished. Szybko odbierz i potwierdź żądanie, umieść pracę w kolejce do przetwarzania asynchronicznego i nie czekaj na finished w ramach żądania: eksport może potrzebować Twojej odpowiedzi, aby się zakończyć. Dla powiadomienia o statusie finished zawierającego identyfikator uzgodnij i skonfiguruj z DocBits konkretny wyzwalacz i payload. Nie zakładaj, że standardowy webhook eksportu ma taki kontrakt. Administracyjna operacja `POST /export-configurations/webhook` jest osobnym kontraktem konfiguracji; przed użyciem sprawdź jej schemat i uprawnienia w Swaggerze.


Powiadomienie jest sygnałem dla Twojej integracji, aby pobrała dokument. Dla przepływu dokumentów ze statusem finished skonfiguruj uzgodniony webhook i użyj identyfikatora dokumentu podanego w powiadomieniu. Dokładna struktura JSON i sposób dostarczania wymagają potwierdzenia dla Twojej konfiguracji; nie zakładaj, że samo powiadomienie zawiera wyodrębnione dane lub plik dokumentu.

1. Odbierz i uwierzytelnij powiadomienie zgodnie z uzgodnionym kontraktem. Odczytaj identyfikator dokumentu i zapisz go wraz ze zdarzeniem na potrzeby diagnostyki.
2. Pobierz dokument, używając jego identyfikatora i identyfikatora organizacji. Przy programowym tworzeniu żądań stosuj kodowanie URL wartości parametrów:

   ```bash
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/document/by-id/$DOC_ID" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     -H "X-API-KEY: $DOCBITS_API_KEY"
   ```

3. Sprawdź odpowiedź w Swaggerze swojego środowiska i porównaj wyodrębnione pola nagłówka, tabele, typ oraz status dokumentu z dokumentem w DocBits. Kontynuuj eksport tylko wtedy, gdy zwrócony status jest oczekiwanym statusem finished; zbadaj nieoczekiwane statusy. Zmapuj pola wymagane przez system odbierający. Sprawdź treść odpowiedzi pod kątem błędów, w tym `success: false` również przy statusie HTTP 200. Sama pomyślna odpowiedź HTTP nie potwierdza powodzenia dalszego przesyłania.
4. Aby pobrać plik dokumentu, sprawdź `GET /resource/document/{doc_id}/{filename}` w Swaggerze. Przyjmuje parametry zapytania `token`, `org_id` i opcjonalny `download` oraz zwraca strumień pliku. Ta trasa weryfikuje token zapytania tym samym walidatorem co uwierzytelnianie kluczem API w nagłówku; sam nagłówek `X-API-KEY` nie jest odczytywany przez tę trasę plikową. Potwierdź z DocBits akceptowane dane uwierzytelniające i dokładną nazwę pliku dla swojego środowiska. Aby wykonać test z zatwierdzonym tokenem i nazwą pliku, ustaw `DOCBITS_FILE_TOKEN` i wyeksportuj `DOCBITS_FILENAME` jako zmienną środowiskową, a następnie zakoduj komponent ścieżki dla URL przed zbudowaniem adresu:

   ```bash
   ENCODED_FILENAME=$(python3 -c 'import os, urllib.parse; print(urllib.parse.quote(os.environ["DOCBITS_FILENAME"], safe=""))')
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/resource/document/$DOC_ID/$ENCODED_FILENAME" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     --data-urlencode "token=$DOCBITS_FILE_TOKEN" \
     --data-urlencode "download=true" \
     --output downloaded-document
   ```

   Dane uwierzytelniające w parametrach zapytania mogą pojawić się w argumentach procesów klienta, logach proxy, historii przeglądarki i monitoringu; ogranicz dostęp i maskuj je. Potwierdź, który plik odpowiada dokumentowi oryginalnemu lub przetworzonemu i czy potrzebne są załączniki. Implementacja może próbować alternatywnych ścieżek plików, dlatego sprawdź zwróconą zawartość zamiast wnioskować o jej pochodzeniu na podstawie żądanej nazwy.
5. Przekaż dane i plik do miejsca docelowego i zapisz wynik pod identyfikatorem dokumentu DocBits. Zapewnij odporność odbiornika i dalszego przesyłania na zduplikowane powiadomienia; przed ponowieniem przesyłania sprawdź, czy dokument już istnieje w miejscu docelowym.

Przetestuj cały przepływ na znanym dokumencie ze statusem finished. Porównaj identyfikator i wyodrębnione wartości w DocBits, webhooku, odpowiedzi API i miejscu docelowym. Przetestuj również brakujący dokument lub dokument bez uprawnień dostępu, tymczasowy błąd miejsca docelowego i powtórzone powiadomienie. Uzgodnij sposób wykrywania i odzyskiwania brakujących lub nieudanych powiadomień; nie zakładaj określonej polityki ponawiania w DocBits.

## Import: wyślij dane dostawców i zamówień zakupu <a id="import-send-supplier-and-purchase-order-data"></a>

![Import i weryfikacja danych podstawowych](../../.gitbook/assets/api-integration-import-pl.png)

Import danych podstawowych przyjmuje CSV jako dane formularza multipart. System wywołujący dostarcza dane; w tym przepływie DocBits nie pobiera ich z systemu źródłowego. Import używa organizacji powiązanej z uwierzytelnionym kluczem API; opcjonalny parametr `sub_org_id` wybiera podorganizację, jeśli jest to dozwolone. W Swaggerze znajdź `POST /master_data_lookup/import_data` i sprawdź schemat oraz obsługiwane typy dla swojego środowiska.

| Pole formularza | Przeznaczenie |
| --- | --- |
| `data_type` | Wybierz `supplier` lub `purchase_order`. |
| `file` | Plik CSV do importu. Przy używaniu pliku pozostaw `csv_data` puste: niepuste `csv_data` ma pierwszeństwo. |
| `delimiter` | Separator CSV: `,` lub `;`. Ustaw wartość zgodną z plikiem. |
| `replace_all` | Domyślnie `false`. `true` usuwa istniejące dane wybranego typu przed importem; w przypadku dostawców i zamówień zakupu może to dotyczyć istniejących rekordów organizacji. Nie używaj tej opcji do importu przyrostowego. |
| `on_conflict` | Domyślnie `REPLACE`; `IGNORE` pomija istniejące rekordy tam, gdzie jest obsługiwane. Nie zapobiega to usuwaniu, gdy `replace_all=true`. Potwierdź zachowanie we wdrożonej wersji. |
| `sub_org_id` | Opcjonalne ograniczenie do podorganizacji. Potwierdź z administratorem zamierzony zakres i dostęp. |

Najpierw sprawdź dostępne zbiory danych i pola. Na przykład wyświetl zbiory danych, a następnie sprawdź zbiór dostawców:

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_types" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_fields" \
  --data-urlencode "dataset_name=supplier" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Jeśli zakres obejmuje podorganizację, dodaj `--data-urlencode "sub_org_id=$DOCBITS_SUB_ORG_ID"` do odpowiednich żądań GET i uwzględnij `-F "sub_org_id=$DOCBITS_SUB_ORG_ID"` w imporcie. Potwierdź nazwy zbiorów danych, mapowanie pól i uprawnienia we własnym środowisku.

### Zaprojektuj przepływ dostawców i zamówień <a id="design-the-supplier-and-order-feed"></a>

Zacznij od zdefiniowania stabilnych identyfikatorów i mapowania każdego pola źródłowego do DocBits. Importuj dostawców przed zamówieniami i sprawdź, czy odpowiedni dostawca istnieje. Uzgodnij z administratorem DocBits, jak `supplier_id` zamówienia odnosi się do dostawcy w Twojej konfiguracji; nie zakładaj automatycznej zgodności identyfikatora ze źródłowego ERP. Typowy plan mapowania:

| Wartość źródłowa | CSV dostawców | CSV zamówień zakupu | Kontrola integracji |
| --- | --- | --- | --- |
| Identyfikator dostawcy | `supplier_number` | `supplier_id` | Potwierdź relację identyfikatorów w DocBits przed importem zamówień. |
| Nazwa dostawcy | `supplier_name` | `supplier_name` | Zachowaj zgodność nazw ze zidentyfikowanym dostawcą. |
| Identyfikator firmy/klienta | `customer_number` | Zgodnie z uzgodnionym mapowaniem | Zachowaj spójny zakres organizacji i firmy. |
| Identyfikator zamówienia | — | `purchase_order_number` | Używaj stabilnej wartości i powtarzaj ją dla każdej pozycji. |
| Identyfikator pozycji | — | `line_number` | Używaj stabilnej, odrębnej wartości dla każdej pozycji zamówienia. |
| Artykuł, ilość, jednostka i cena | — | `item_id`, `quantity`, `unit_of_measure`, `unit_price` | Zmapuj jednostki i liczby dziesiętne ze źródła i zweryfikuj dopasowanie w DocBits. |

Przy początkowym ładowaniu przetestuj małą partię, zweryfikuj rekordy i zwiększaj zakres w kontrolowanych partiach. Przy cyklicznych aktualizacjach wysyłaj zmienione rekordy z `replace_all=false` i świadomie wybieraj zachowanie przy konflikcie. `REPLACE` nie jest częściowym PATCH: importer przypisuje zmapowane wartości z przesłanego wiersza, więc pominięte pola mogą nadpisać istniejące wartości pustymi. Przy aktualizacjach wysyłaj pełny uzgodniony rekord i testuj go na wdrożonej wersji. Istniejące pozycje zamówienia zakupu pominięte w późniejszym CSV nie są automatycznie usuwane przez ten importer; uzgodnij i przetestuj osobną strategię cyklu życia usuniętych lub zamkniętych pozycji. Unikaj `replace_all=true` przy danych przyrostowych: usuwa wybrany istniejący zbiór danych przed załadowaniem, nawet z `IGNORE`.

Zacznij od małego, zatwierdzonego pliku testowego. Na przykład zapisz poniższą zawartość jako `suppliers.csv`, zastępując fikcyjne wartości odpowiednimi danymi testowymi:

```csv
customer_number,supplier_number,supplier_name,country_code
TEST-CUSTOMER,SUP-001,Example Supplier,DE
```

Wyślij go jako import przyrostowy:

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=supplier" \
  -F "file=@suppliers.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

Dla zamówienia zakupu utwórz osobny CSV, na przykład `purchase-orders.csv`. Każdy wiersz reprezentuje pozycję zamówienia. Pierwszy wiersz zamówienia dostarcza wartości nagłówka; powtarzaj ten sam numer zamówienia i spójne wartości nagłówka dla każdej pozycji. Są to przykładowe pola, a nie pełne mapowanie produkcyjne:

```csv
purchase_order_number,supplier_id,supplier_name,line_number,item_id,description,quantity,unit_of_measure,unit_price,currency
PO-001,SUP-001,Example Supplier,10,ITEM-001,Example item,2,EA,12.50,EUR
PO-001,SUP-001,Example Supplier,20,ITEM-002,Second item,1,EA,5.00,EUR
```

Wyślij to zamówienie zakupu za pomocą:

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=purchase_order" \
  -F "file=@purchase-orders.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

Zapoznaj się z [opisem pól CSV](../importing-supplier-and-purchase-order-data-into-docbits-from-csv-files.md#specyfikacje-csv-dla-zamówienia-zakupu) i uzyskaj pełne mapowanie pól dla swojej organizacji, w szczególności identyfikatorów dostawców, jednostek, statusów i identyfikatorów pozycji. Sprawdź utworzony nagłówek i każdą pozycję w DocBits przed zautomatyzowaniem kolejnych importów.

Dla nowego zamówienia zakupu z dwiema pozycjami implementacja liczy nagłówek i obie pozycje jako trzy wstawione rekordy. Import zwraca znacznik sukcesu JSON i komunikat, na przykład dla jednego nowo dodanego dostawcy: `{"success": true, "message": "Record(s) inserted: 1,  updated: 0 successfully"}`; liczby znajdują się w komunikacie. Sprawdź zarówno treść odpowiedzi, jak i status HTTP, w tym ewentualny znacznik sukcesu, błędy oraz liczby wstawionych/zaktualizowanych rekordów. Sprawdź rzeczywistego dostawcę lub zamówienie zakupu i jego pozycje w DocBits, a następnie powtórz kontrolowany import, aby zweryfikować wybrane zachowanie przy konflikcie. Zachowaj identyfikatory źródłowe i porównuj liczby rekordów, aby można było badać nieudane lub niekompletne partie. Planuj kolejne importy w integracji klienta dopiero po zweryfikowaniu mapowania i sposobu aktualizacji.

### Odczytaj i uzgodnij dane <a id="read-back-and-reconcile"></a>

Pobierz pierwszą stronę rekordów dostawców; użyj `purchase_order`, aby sprawdzić zamówienia. Zwiększaj `skip` o rozmiar strony, aż sprawdzisz wszystkie istotne strony. Używaj tej samej organizacji i, w stosownych przypadkach, podorganizacji co przy imporcie. Porównuj stabilne identyfikatory i rzeczywiste pola, a nie tylko liczby wierszy. Potwierdź filtrowanie i strukturę odpowiedzi w Swaggerze swojego środowiska; odczyty danych podstawowych mogą być buforowane.

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_data" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "skip=0" \
  --data-urlencode "limit=10" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Aby uzyskać migawkę CSV, poniższa operacja zapisuje odpowiedź do lokalnego pliku; wybierz odpowiedni zbiór danych i separator. Sprawdzona implementacja ogranicza ten eksport do 100 000 rekordów. Do większych uzgodnień używaj `get_data` z paginacją. Sprawdź zawartość i zakres przed użyciem jako dowodu uzgodnienia:

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/download_csv" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "delimiter=," \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  --output suppliers-export.csv
```

## Rozwiązywanie problemów <a id="troubleshooting"></a>

| Objaw | Co sprawdzić |
| --- | --- |
| Błąd uwierzytelniania lub dostępu | Bazowy URL, środowisko, klucz, organizację i uprawnienia; potwierdź uwierzytelnianie operacji w Swaggerze. |
| Nie znaleziono dokumentu | Identyfikator z powiadomienia, organizację, środowisko i dostęp do dokumentu. |
| CSV odrzucony lub wykryto tylko jedną kolumnę | Kodowanie pliku, nazwy nagłówków i wybrany separator. Przy wysyłaniu pliku pozostaw `csv_data` puste. |
| Import przyjęty, ale dane są nieobecne lub nieoczekiwane | Treść odpowiedzi i liczby rekordów, organizację/podorganizację, mapowanie pól i ustawienie konfliktu; sprawdź rekordy w DocBits. |
| Powiadomienie odebrane, ale miejsce docelowe jest puste | Powiąż zdarzenia za pomocą identyfikatora dokumentu; osobno sprawdź pobieranie, mapowanie i przesyłanie do miejsca docelowego. |

Na potrzeby wsparcia podaj środowisko, operację, datę i godzinę, identyfikator dokumentu lub partii oraz odpowiedź błędu oczyszczoną z danych wrażliwych. Nie udostępniaj kluczy API ani niezanonimizowanych wrażliwych danych dokumentów. Wdrożenie integracji i pomoc podlegają uzgodnionemu zakresowi usług.

## Zakres weryfikacji

Ścieżki i parametry operacji sprawdzono względem opublikowanego produkcyjnego kontraktu OpenAPI i implementacji. Przykładów nie wykonano na organizacji klienta z rzeczywistymi danymi uwierzytelniającymi; zweryfikuj dane uwierzytelniające, uprawnienia, zachowanie webhooka i wybór plików w środowisku testowym.
