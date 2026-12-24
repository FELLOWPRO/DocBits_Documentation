# Classification and Extraction

## Przegląd

**Classification and Extraction** steruje tym, jak DocBits rozpoznaje, jaki rodzaj dokumentu otrzymał (klasyfikacja), i jak odczytuje z niego wartości oraz tabele (ekstrakcja). Administratorzy używają tej strony do dostrajania podziału dokumentów, ekstrakcji tabel, porównywania kwot i automatycznego przypisywania typu dokumentu dla całej organizacji. Zmiany dotyczą dokumentów przetwarzanych później.

W tych ustawieniach możesz:

* Sterować tym, jak przesyłane dokumenty są **dzielone** i ile stron jest przetwarzanych
* Konfigurować **formatowanie kwot** na potrzeby porównywania kwot
* Skonfigurować **ekstrakcję tabeli**, w tym model AI używany dla poszczególnych dostawców
* Przełączać przetwarzanie nieobsługiwanych plików **ZUGFeRD**
* Definiować **reguły klasyfikacji**, które automatycznie przypisują typ dokumentu
* Przeglądać **AI Models** i ich wytrenowane etykiety

Strona ma zakładki **General** i **Classification Rules**, a także **AI Models**, gdy moduł modeli i etykiet jest włączony dla Twojej organizacji. Własne modele klasyfikacji i etykiety w **AI Models** są oddzielone od selektora poziomu ekstrakcji w **General → Extraction**.

| Zakładka | Zawartość |
|---|---|
| General | Document Splitting, Document Processing, Amount Formatting, Table Extraction, Electronic Document |
| Classification Rules | Reguły regex, które klasyfikują dokumenty po nazwie źródła |
| AI Models | Własne wytrenowane modele z ich etykietami, typami dokumentów i priorytetem |

## Dostęp do ustawień Classification and Extraction

Przejdź do **Settings** → **Document Processing** → **Classification and Extraction**.

## Które ustawienie działa na którym etapie procesu?

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/process-extraction-en-20261028.png" alt="Proces od pliku do rozpoznanych danych: dane wejściowe, typ dokumentu, wyodrębnione wartości i wynik"><figcaption><p><em>Ilustracja · angielski</em> — Klasyfikacja i ekstrakcja na poszczególnych etapach procesu. Diagram jest schematyczny; o rzeczywistym zachowaniu decydują aktywne ustawienia Twojej organizacji.</p></figcaption></figure>
<!-- English source image: process-extraction-en-20261028.png -->

Klasyfikacja odpowiada na pytanie **„Co to za dokument?”**. Ekstrakcja odpowiada na pytanie **„Jakie wartości zawiera?”**. Ustawienia na tej stronie wpływają na różne punkty przetwarzania i nie należy ich rozumieć jako pojedynczego przełącznika AI.

1. **Przygotuj dane wejściowe:** W przypadku plików PDF można użyć istniejącego tekstu lub OCR; obsługiwane dokumenty elektroniczne mogą dostarczyć wartości strukturalne. Aktywowany podział może rozdzielić przychodzący dokument na podstawie skonfigurowanych kryteriów kodu kreskowego lub QR.
2. **Określ typ dokumentu:** Reguły klasyfikacji i modele przypisują dokumenty do typu, a w razie potrzeby do podtypu. To przypisanie należy odróżnić od późniejszej ekstrakcji pól i tabel.
3. **Wyodrębnij wartości:** Tabele mogą podążać różnymi ścieżkami w zależności od konfiguracji i obowiązujących zapisanych reguł. Pola nagłówka mają własne wskaźniki źródła. Sam wybrany model AI nie wyjaśnia więc wartości każdego wiersza lub pola.
4. **Prześledź wynik:** Na ekranie walidacji sprawdź, która zakładka tabeli zawiera wiersze i jaki wskaźnik źródła ma pole nagłówka. Jeśli brakuje etapu przetwarzania, przed zmianą ustawień przeczytaj dzienniki dokumentu.

### Rozróżnij ścieżkę reguły od ścieżki AI

Odpowiednie zapisane reguły tabel mogą określać ekstrakcję tabeli dla danego szablonu lub dostawcy. Bez odpowiednich reguł można użyć ścieżki AI, gdy ekstrakcja tabeli AI jest aktywna. Poszczególne kolumny mogą mieć własne opcje AI. Pole nagłówka wypełnione przez AI nie oznacza, że tabela również została wyodrębniona przez AI; pola nagłówka i tabele są rozstrzygane osobno.

Przewodnik diagnostyczny [Która ścieżka ekstrakcji została wykorzystana?](../../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) objaśnia zakładki, identyfikatory źródeł i protokoły. Strona [AI model](ai-model.md) objaśnia standard organizacji i nadpisania związane z szablonami.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-193-general-overview-en-20261030.png" alt="Classification and Extraction z sekcjami General, Classification Rules i AI Models oraz Document Splitting i Document Processing"><figcaption><p><em>Ilustracja · angielski</em> — General zawiera ustawienia przetwarzania. AI Models jest tutaj widoczne, ponieważ moduł jest włączony; jego własne modele klasyfikacji są oddzielone od selektora poziomu ekstrakcji.</p></figcaption></figure>
<!-- English source image: dbdc-193-general-overview-en-20261030.png -->

## General

{% hint style="warning" %}
Ustawienia tutaj obowiązują dla całej organizacji i dla dokumentów przetwarzanych później. Uruchom dokument ponownie (restart), aby wyodrębnić go ze zmienionym ustawieniem.
{% endhint %}

Zakładka **General** grupuje ustawienia w zwijane sekcje. Większość kontrolek zapisuje się po zmianie wartości. Zmieniony, niepusty **Barcode Pattern** korzysta ze swojej akcji walidacji/**Save**, a zmiana wersji ekstrakcji tabeli wymaga potwierdzenia. Przed edycją kontrolki sprawdź organizację i zamierzone zachowanie.

### Document Splitting

**Split** decyduje, czy przesyłany dokument jest dzielony na kilka dokumentów, gdy na jednej z jego stron pojawi się kod kreskowy. Lista rozwijana oferuje:

* **Do not split uploaded documents** – ustawienie domyślne; dokument jest przetwarzany jako jeden plik.
* **Split by Barcode/QR-Code** – dokument jest dzielony przy każdym wykrytym kodzie kreskowym.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-193-document-splitting-en-20261030.png" alt="Document Splitting z podziałem według kodu kreskowego i kodu QR, wybranymi typami kodów kreskowych oraz ukrytym polem Barcode Pattern"><figcaption><p><em>Ilustracja · angielski</em> — Przed zmianą sprawdź metodę podziału i typy kodów kreskowych.</p></figcaption></figure>
<!-- English source image: dbdc-193-document-splitting-en-20261030.png -->

Gdy wybrano **Split by Barcode/QR-Code**, pojawiają się dwa kolejne pola:

* **Barcode Type** – jeden lub więcej typów kodów kreskowych do wykrycia, na przykład *CODE-128* lub *QR-CODE*.
* **Barcode Pattern** – wyrażenie regularne, które musi pasować do wartości kodu kreskowego, zanim podział zostanie uruchomiony. Pozostaw je puste, aby dzielić przy dowolnym kodzie wybranych typów. Wzorzec jest walidowany przed zapisaniem; niepoprawne wyrażenie jest zgłaszane natychmiast.

Po udanym podziale dokument nadrzędny zostaje usunięty, a strony są dalej przetwarzane jako osobne dokumenty, które współdzielą ten sam batch.

<figure><img src="../../../../.gitbook/assets/anatomy-barcode-split.svg" alt="Izometryczna ilustracja ośmiu arkuszy w tacy, nad którymi skaner odczytuje kod kreskowy na arkuszu 6. Przekładki stoją przed arkuszami 3 i 6 i dzielą arkusze na trzy dokumenty, a jedna gumka recepturka obejmuje całą tacę."><figcaption><p>Przykład ze wzorcem <code>^INV\d{6}$</code>: kody na arkuszach 3 i 6 pasują i każdy z nich rozpoczyna nowy dokument, kod na arkuszu 4 nie pasuje i niczego nie dzieli, a gumka recepturka oznacza batch, który współdzielą powstałe dokumenty.</p></figcaption></figure>

### Document Processing

**Pages to process** ogranicza, ile stron jest poddawanych OCR, klasyfikacji i ekstrakcji na dokument.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-193-document-processing-en-20261030.png" alt="Document Processing z ustawieniem Pages to process równym 10 i wyjaśnieniem, że późniejsze strony pozostają przechowywane i tylko do odczytu"><figcaption><p><em>Ilustracja · angielski</em> — W tym przykładzie limit to 10 przetwarzanych stron. Pole wyjaśnia, że pusta wartość lub 0 oznacza wszystkie strony; wyświetlana wartość nie została zmieniona.</p></figcaption></figure>
<!-- English source image: dbdc-193-document-processing-en-20261030.png -->

* Pusta wartość lub **0** oznacza, że przetwarzane są wszystkie strony.
* Liczba *N* ogranicza OCR, klasyfikację i ekstrakcję do pierwszych *N* stron. Cały dokument jest nadal przechowywany, wyświetlany i eksportowany; strony poza limitem są pokazywane w trybie tylko do odczytu.

### Amount Formatting

Dwa przełączniki kontrolują, jak kwoty są porównywane z danymi podstawowymi i zamówieniami zakupu.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-193-amount-formatting-en-20261030.png" alt="Amount Formatting z opcjami Allow Rounding During Amount Comparison i Require Exact Match for Amount Comparison"><figcaption><p><em>Ilustracja · angielski</em> — W tym przykładzie oba przełączniki porównywania kwot są wyłączone. Przed zmianą któregokolwiek z nich sprawdź zamierzoną politykę.</p></figcaption></figure>
<!-- English source image: dbdc-193-amount-formatting-en-20261030.png -->

| Allow Rounding | Require Exact Match | Dozwolona różnica przy porównywaniu kwot |
| --- | --- | --- |
| wyłączone | wyłączone | ±0.05 (zachowanie domyślne) |
| włączone | wyłączone | ±0.5 |
| wyłączone | włączone | brak, kwoty muszą zgadzać się dokładnie |

Tylko jeden z dwóch przełączników może być aktywny jednocześnie; włączenie jednego wyłącza drugi. Dokładne dopasowanie wybierz tylko wtedy, gdy Twoje dane podstawowe i zamówienia zakupu mają te same kwoty co do grosza.

### Table Extraction

{% hint style="info" %}
**Warunki wstępne działającej ekstrakcji tabeli**

* Typ dokumentu ma **kolumny tabeli** (Settings → Document Processing → Document Types → [Table Columns](../../global-settings/document-types/table-columns/README.md)). Bez kolumn nie ma do czego wyodrębniać.
* Poniżej włączona jest opcja **Table Extraction** lub **AI Table Extraction**, dla całej organizacji.
* Dokument ma czytelny tekst: wykonano OCR albo dla plików PDF utworzonych cyfrowo używany jest E-Text ([OCR Settings](../ocr-settings.md)).
* Szkolenie i nadpisania modelu AI działają **dla każdego układu osobno**, a nie według nazwy dostawcy. Wytrenowana tabela dotyczy wszystkich dokumentów, które DocBits przypisuje do tego układu. Zwykle pochodzą one od jednego dostawcy, ale mogą też pochodzić od innego dostawcy, który używa bardzo podobnego układu.
{% endhint %}

Tabele z dokumentów możesz wyodrębniać, włączając opcję **Table Extraction** lub **AI Table Extraction**. Wytrenowana tabela (oparta na AI lub ręczna) jest zawsze powiązana z rozpoznanym układem.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-193-table-extraction-en-20261030.png" alt="Kontrolki ekstrakcji dla ekstrakcji tabeli opartej na regułach i na AI, tryb wizji, ekstrakcja strukturalna, ukryte pola i selektor modelu AI"><figcaption><p><em>Ilustracja · angielski</em> — Selektor poziomu ekstrakcji znajduje się w General → Extraction.</p></figcaption></figure>
<!-- English source image: dbdc-193-table-extraction-en-20261030.png -->

**Table Extraction:** Włącza ekstrakcję tabeli opartą na regułach. Tabele trenuje się dla każdego układu na ekranie walidacji (*Go to table extraction view*).\
Więcej o szkoleniu [tutaj](../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).

**AI Table Extraction:** Wykorzystuje AI do wyodrębnienia tabeli dowolnego dostawcy bez szkolenia. Jeśli wyniki dla jednego układu nie są wystarczająco dokładne, wytrenuj tabelę na dokumencie o tym układzie; zapisane reguły mają wtedy pierwszeństwo przed AI dla tego układu.

**Use Table Extraction Vision (AI):** Wybierz dane wejściowe dla ekstrakcji tabeli AI z listy z czterema trybami. To wybór trybu, a nie osobny przełącznik włącz/wyłącz. Zmiana wybranego trybu zapisuje ustawienie natychmiast:

* **Off (text only)** – Używany jest tylko tekst z OCR.
* **Images only** – Odczytywany jest wyłącznie obraz strony.
* **Hybrid (text and images)** – Warstwa tekstowa i obraz strony są łączone w tym samym żądaniu.
* **Auto (decided per document)** – DocBits wybiera dla każdego dokumentu sam tekst albo wejście hybrydowe.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-3-four-vision-options-en-20261031.png" alt="Bieżąca angielska lista Vision pokazująca Off (text only), Images only, Hybrid (text and images) i Auto (decided per document)"><figcaption><p><em>Ilustracja · angielski</em> — Cztery tryby wejścia.</p></figcaption></figure>
<!-- English source image: dbdc-3-four-vision-options-en-20261031.png -->

**Use Structured Extraction (AI):** Przełącznik ustawia domyślne zachowanie organizacji dla wyniku strukturalnego. Żądane kolumny zależą od trzystanowego wyboru Use AI; znaczenie mają też nadpisania szablonu i szkolenie dostawcy. Przeczytaj pełny [przewodnik po konfiguracji, podglądzie i przykładzie](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md) dla Structured Output for Tables.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/structured-output-settings-en-20261104.png" alt="Bieżące kontrolki ekstrakcji. Structured Output jest w tej istniejącej konfiguracji wyłączony, dlatego nie jest pokazywany podgląd schematu."><figcaption><p><em>Ilustracja · angielski</em> — Bieżące kontrolki ekstrakcji. Structured Output jest w tej istniejącej konfiguracji wyłączony, dlatego nie jest pokazywany podgląd schematu.</p></figcaption></figure>
<!-- English source image: structured-output-settings-en-20261104.png -->

**Table Extraction for Costing Element:** Po włączeniu DocBits może wyodrębniać elementy kosztowe z tabel na poziomie pozycji i odpowiednio je klasyfikować.\
Szczegółowe wyjaśnienie [tutaj](table-extraction-for-costing-element.md).

**Auto Extract Tax Code:** Po włączeniu system automatycznie wypełnia pole **Tax Code** na ekranie Validation, pod warunkiem że pole kodu podatkowego jest skonfigurowane.\
Więcej informacji o tym ustawieniu [tutaj](auto-extract-tax-code.md).

**Save extraction rules (Admin only):** Tylko administratorzy mogą kliknąć *Save Rules* w szkoleniu tabeli. Włącz tę opcję, gdy użytkownicy zapisują reguły, które psują ekstrakcję dostawcy.

**Extract hidden fields:** Pola oznaczone jako ukryte w ustawieniach pól są również wyodrębniane. Użyj tej opcji, gdy wartość jest potrzebna dla reguły lub eksportu, ale nie powinna być pokazywana na ekranie walidacji.

**AI Model:** Ustawia model organizacji dla ekstrakcji pól i tabel. Menu oferuje Full, Fast, Nexus, Nexus Flash, Auto i Auto Nexus. Sprawdź dostępność, jakość, czas działania i koszt na reprezentatywnych dokumentach. Poziom nie zawsze jest najdokładniejszy lub najszybszy dla każdego dokumentu. Nadpisania szablonów mogą zastąpić ustawienie organizacji. Tabela pod selektorem pokazuje:

* Którzy **dostawcy** używają którego modelu AI
* Czy używają ekstrakcji strukturalnej (AI) i E-Text
* Opcje usunięcia wpisu i zresetowania w ten sposób dostawcy do wartości domyślnej

To ustawienie jest szczegółowo opisane [tutaj](ai-model.md).

#### Dlaczego tabela wygląda inaczej u każdego dostawcy?

Przetwarzanie tabeli zależy od zapisanych reguł i ustawień w kontekście odpowiedniego dostawcy lub szablonu:

* **Zapisane reguły** (szkolenie tabeli): położenie tabeli i mapowanie jej kolumn w układzie tego dostawcy.
* **Tagi tabeli AI i reguły formatowania**: wskazówki zapisane przez użytkownika dla tabeli AI tego układu.
* **Model AI właściwy dla szablonu:** Wybór dokonany na ekranie walidacji jest zapisywany dla organizacji i bieżącego szablonu ekstrakcji. Nie zmienia automatycznie każdego szablonu tego samego dostawcy. Bez nadpisania używane jest obowiązujące ustawienie organizacji.

Dlatego dostawca A z zapisanymi regułami pokazuje deterministyczną tabelę w zakładce *Extracted table* na ekranie walidacji, a dostawca B bez reguł otrzymuje *AI Extracted table*. Aby dostawca B zachowywał się jak A, wytrenuj raz tabelę dostawcy B. Aby zresetować dostawcę, usuń jego reguły na ekranie walidacji albo zresetuj jego dane szkoleniowe w tabeli AI Model. Zakłada to, że DocBits przypisuje A i B do różnych układów: jeśli obaj mają wspólny układ, mają też wspólne zapisane reguły, a ich usunięcie dotyczy obu.

<a id="preference-keys"></a>

#### Klucze preferencji

Każdy przełącznik w tej sekcji jest zapisywany jako preferencja organizacji. Użyj klucza, gdy ustawiasz wartość przez API (`/preferences/set_preference`), skrypt lub DocBits MCP (`get_preference` / `set_preference`).

| Ustawienie (etykieta w interfejsie) | Klucz preferencji | Wartości | Wartość domyślna | Zakres |
|---|---|---|---|---|
| Split | `SPLIT_DOCUMENT_ON_BARCODE` | `true` / `false` | `false` | Organizacja |
| Barcode Type | `SPLIT_DOCUMENT_BARCODE_TYPE` | lista nazw typów kodów kreskowych | puste | Organizacja |
| Barcode Pattern | `SPLIT_DOCUMENT_BARCODE_PATTERN` | ciąg wyrażenia regularnego | puste | Organizacja |
| Pages to process | `RESTRICT_TO_PAGES` | liczba; puste lub `0` = wszystkie strony | `150` (zobacz uwagi) | Organizacja |
| Allow Rounding During Amount Comparison | `AMOUNTS_ROUNDING` | `true` / `false` | `false` | Organizacja |
| Require Exact Match for Amount Comparison | `AMOUNTS_NO_ROUNDING` | `true` / `false` | `false` | Organizacja |
| Table Extraction | `TABLE_EXTRACTION_SETTING` | `true` / `false` | `false` | Organizacja |
| AI Table extraction | `USE_AI_TABLE_EXTRACTION` | `true` / `false` | `false` | Organizacja |
| Use Table Extraction Vision (AI) | `TABLE_EXTRACTION_VISION_MODE` | `off`, `vision`, `hybrid`, `auto`; gdy nie ustawiono, tryb wyznacza starsza preferencja | puste, daje `off` (zobacz uwagi) | Organizacja |
| Use Table Extraction Vision (AI) – starszy przełącznik | `TABLE_EXTRACTION_USE_VISION` | `true` / `false`; w praktyce oznacza `vision` | `false` | Organizacja |
| Use Structured Extraction (AI) | `USE_STRUCTURED_EXTRACTION` | `true` / `false` | wartość środowiska (zobacz uwagi) | Organizacja; możliwe nadpisanie dla układu |
| Table extraction for costing element | `CHARGES_TABLE_EXTRACTION` | `true` / `false` | `false` | Organizacja |
| Auto extract tax code | `AUTO_EXTRACT_TAX_CODE` | `true` / `false` | `false` | Organizacja |
| Save extraction rules (Admin only) | `ONLY_ADMIN_CAN_SAVE_RULES` | `true` / `false` | `false` | Organizacja |
| Extract hidden fields | `EXTRACT_HIDDEN_FIELDS` | `true` / `false` | `true` | Organizacja |
| AI Model | `AI_MODEL` | nazwa poziomu: Full, Fast, Nexus, Nexus Flash, Auto, Auto Nexus (ustawiana przez selektor AI Model; zapisanymi wartościami technicznymi zarządza DocBits) | wartość środowiska (zobacz uwagi) | Organizacja; możliwe nadpisanie dla układu |
| Table extraction version (okno potwierdzenia) | `TBL_EXT_VERSION` | ciąg wersji | – | Organizacja |
| OCR Settings → Use AI data for tables if available | `USE_AI_DATA_FOR_TABLE` | `true` / `false` | `true` | Organizacja |
| OCR Settings → Use E-Text if available | `USE_ETEXT_IF_AVAILABLE` | `true` / `false` | `true` | Organizacja; możliwe nadpisanie dla układu |

Uwagi:

* Preferencje logiczne są zapisywane jako ciągi `true` / `false`. Klucz, który nie został ustawiony, używa wartości domyślnej tego ustawienia; w interfejsie **Extract hidden fields** jest pokazane jako włączone, gdy nie ustawiono wartości. Nie zakładaj, że każdy brakujący klucz oznacza fałsz. W przypadku większości tych kluczy DocBits zamienia `1` lub `0` na `true` / `false`. Nie robi tego dla każdego klucza: na przykład `USE_STRUCTURED_EXTRACTION`, `EXTRACT_HIDDEN_FIELDS` i `CHARGES_TABLE_EXTRACTION` są zapisywane dokładnie tak, jak zostały wysłane. Zawsze wysyłaj `true` lub `false`.
* `RESTRICT_TO_PAGES`: dopóki organizacja nie zapisała własnej wartości, obowiązuje wartość domyślna `150` stron. Zapisana pusta wartość lub `0` oznacza wszystkie strony.
* `AI_MODEL` i `USE_STRUCTURED_EXTRACTION` nie mają stałej wartości domyślnej: dopóki organizacja nie zapisała własnej wartości, obowiązuje wartość domyślna środowiska DocBits. Strona ustawień pokazuje obowiązującą wartość. Dla nowego układu bez zapisanych reguł tabeli DocBits może automatycznie włączyć ekstrakcję strukturalną i zapisać to dla tego układu, zobacz [Structured Output dla tabel](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* Nieustawiony `TABLE_EXTRACTION_VISION_MODE` jest wyznaczany ze starszego przełącznika `TABLE_EXTRACTION_USE_VISION`: `true` daje `vision`, każda inna wartość daje `off`.
* Zmiana klucza obowiązuje dla dokumentów przetwarzanych później. Uruchom dokument ponownie, aby wyodrębnić go z nowym ustawieniem.
* `AI_MODEL`, `USE_STRUCTURED_EXTRACTION` i `USE_ETEXT_IF_AVAILABLE` można nadpisać dla pojedynczego układu: administrator otwiera dokument o tym układzie na ekranie walidacji i zmienia ustawienie w **Więcej opcji**. Nadpisanie ma wtedy pierwszeństwo przed preferencją organizacji, a dokument uruchamia się ponownie. Zobacz [Model AI dla konkretnego dostawcy](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md) i [Structured Output dla tabel](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* Przez [DocBits MCP](../../../../advanced-functions-and-tools/docbits-mcp/README.md) `get_preference` odczytuje klucz, a `set_preference` go zapisuje. Zapis wymaga uprawnień administratora organizacji.

### Electronic Document

**Process Unsupported ZUGFeRD PDF:** Po włączeniu nieobsługiwane wersje **ZUGFeRD** będą przetwarzane jako standardowe pliki PDF, a osadzony XML będzie ignorowany.

Listę obsługiwanych wersji **ZUGFeRD** znajdziesz [tutaj](../../global-settings/document-types/edi/zugferd/README.md).

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-193-electronic-document-en-20261030.png" alt="Electronic Document z przełącznikiem Process Unsupported ZUGFeRD PDF"><figcaption><p><em>Ilustracja · angielski</em> — Electronic Document zawiera opcję dla nieobsługiwanych plików PDF ZUGFeRD. Wyświetlany stan to istniejące ustawienie; na potrzeby tego zrzutu nie przetwarzano żadnego dokumentu.</p></figcaption></figure>
<!-- English source image: dbdc-193-electronic-document-en-20261030.png -->

## Classification Rules

Zakładka **Classification Rules** zawiera listę reguł, które automatycznie przypisują typ dokumentu podczas przetwarzania. Każda reguła dopasowuje **wzorzec regex** do nazwy źródła dokumentu i w razie dopasowania ustawia typ dokumentu, a opcjonalnie także podtyp dokumentu.

Przełącz na tę zakładkę, klikając **Classification Rules** na górze strony.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-193-rules-list-en-20261030.png" alt="Classification Rules z wyszukiwaniem po kolumnie, przyciskiem Add i nagłówkami tabeli reguł"><figcaption><p><em>Ilustracja · angielski</em> — Wyszukaj istniejące reguły albo wybierz Add, aby przygotować regułę.</p></figcaption></figure>
<!-- English source image: dbdc-193-rules-list-en-20261030.png -->

Tabela ma jeden wiersz na regułę, z następującymi kolumnami:

* **Type** – gdzie wzorzec jest stosowany. Istnieją dwa typy: **Barcode** i **E-Mail**.
* **Pattern** – wyrażenie regularne zapisane w regule.
* **Document Type** – typ dokumentu przypisywany, gdy wzorzec pasuje.
* **Sub Document Type** – podtyp dokumentu przypisywany, gdy wzorzec pasuje.
* **Sub Organization** – podorganizacja, do której reguła jest ograniczona. Puste pole oznacza, że reguła dotyczy wszystkich podorganizacji.
* **Actions** – menu wiersza z akcjami *Edit* i *Delete*.

Pole wyszukiwania nad tabelą filtruje wszystkie kolumny, łącznie z etykietami wyświetlanymi w kolumnach list rozwijanych.

### Dodawanie nowej reguły klasyfikacji

1.  Kliknij **Add** nad tabelą.

    <figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-193-rule-add-en-20261030.png" alt="Puste okno Configure classification Rule z polami Pattern, Show help, Type, organizacja, typ dokumentu, Cancel i Save"><figcaption><p><em>Ilustracja · angielski</em> — Add otwiera ten pusty formularz reguły.</p></figcaption></figure>
<!-- English source image: dbdc-193-rule-add-en-20261030.png -->
2. Wypełnij pola:
   * **Pattern** (wymagane) – wyrażenie regularne, którego szuka reguła.
   * **Type** (wymagane) – **Barcode** lub **E-Mail**. Decyduje, z którą nazwą źródła wzorzec jest porównywany.
   * **Sub Organization** *(opcjonalnie)* – ogranicza regułę do jednej podorganizacji.
   * **Document Type** – typ dokumentu przypisywany, gdy wzorzec pasuje.
   * **Sub Document Type** *(opcjonalnie)* – bardziej szczegółowy typ; lista zależy od wybranego typu dokumentu. Zmiana typu dokumentu czyści podtyp dokumentu.
3.  Kliknij **Save**.

Okno waliduje wzorzec przed zapisaniem. Wzorzec używany już przez inną regułę jest odrzucany z komunikatem *Pattern already exists*; pusty wzorzec jest odrzucany komunikatem o polu wymaganym.

#### Pomoc dotycząca wzorca

Przełącznik **Show help** pod polem wzorca otwiera wbudowaną ściągawkę z formatami nazw źródła, z którymi wzorzec jest porównywany:

* **O365** – `Shared Email + Folder › Shared Email › Folder › Email › Id`
* **Gmail** – `Email + Folder › Folder › Email › Id`

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-193-rule-pattern-help-en-20261030.png" alt="Pomoc dotycząca wzorca pokazująca formaty nazw źródła O365 i Gmail, przykłady wyrażeń regularnych i wskazówki dopasowania"><figcaption><p><em>Ilustracja · angielski</em> — Show help wyjaśnia, z którą nazwą źródła porównywane jest wyrażenie regularne. Ściągawka i przykłady są wyświetlane bez wpisywania i zapisywania reguły.</p></figcaption></figure>
<!-- English source image: dbdc-193-rule-pattern-help-en-20261030.png -->

Przykłady podane w panelu:

* `.*@acme\.de.*` – dowolne źródło z tej skrzynki
* `^ap@acme\.de:.*` – konkretna skrzynka, dowolny folder

Wskazówka: zakotwicz wzorzec znakami `^` / `$`, aby dopasowanie było dokładne, escapuj kropki jako `\.` i używaj `:` jako separatora pól. Wygrywa pierwszy zestaw pól obecny w nazwie źródła.

Jeśli używasz typu **E-Mail**, wzorzec jest porównywany z nazwami skrzynki i folderu importowanego maila, a nie z treścią dokumentu.

### Edycja reguły klasyfikacji

1.  Kliknij trzy kropki w kolumnie **Actions** reguły, którą chcesz zmienić.
2.  Wybierz **Edit**. Okno otwiera się z bieżącymi wartościami reguły.
3. Wprowadź zmiany we wzorcu, typie, podorganizacji, typie dokumentu lub podtypie dokumentu.
4.  Kliknij **Save**.

Obowiązuje ta sama walidacja co przy dodawaniu reguły: wzorzec nie może być pusty i nie może powielać wzorca innej reguły.

### Usuwanie reguły klasyfikacji

1. Kliknij trzy kropki w kolumnie **Actions**.
2. Wybierz **Delete**.

Reguła zostaje natychmiast usunięta z listy. Usunięcie reguły nie zmienia dokumentów, które zostały już sklasyfikowane.

## AI Models

Zakładka **AI Models** pokazuje własne wytrenowane modele dostępne dla klasyfikacji dokumentów oraz ich etykiety. Pojawia się tylko wtedy, gdy moduł modeli i etykiet jest włączony dla Twojej organizacji.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-193-ai-models-empty-en-20261030.png" alt="Zakładka AI Models wybrana, z komunikatem No Record Found w bieżącej organizacji"><figcaption><p><em>Ilustracja · angielski</em> — AI Models to opcjonalna zakładka dla własnych modeli klasyfikacji i etykiet. W tej organizacji udane odczytanie listy nie zwróciło żadnych modeli; nie opisuje to ustawienia poziomu ekstrakcji.</p></figcaption></figure>
<!-- English source image: dbdc-193-ai-models-empty-en-20261030.png -->

Jeśli dla organizacji nie jest dostępny żaden własny model, zakładka pokazuje *No Record Found!*.

### Modele

Każdy model to rozwijany wpis z:

* **nazwą modelu** oraz plakietką **Default** przy modelu używanym, gdy nic innego nie ma zastosowania.
* liczbą **etykiet** wytrenowanych dla tego modelu.
* po rozwinięciu, dla każdego modelu: **Type**, **First page only** i **Version**.

Pod tymi informacjami wymienione są etykiety modelu.

### Etykiety

Etykiety to elementy, których uczy się model. Każda etykieta mapuje rozpoznawany wzorzec na typ dokumentu.

* **Name** – nazwa etykiety.
* **Next model** – model, który kontynuuje przetwarzanie wyniku tej etykiety.
* **DOC TYPE** – typ dokumentu przypisywany przez etykietę.
* **Sub Document Type** – bardziej szczegółowy typ dla etykiety.
* **Priority** – kolejność, w jakiej etykiety są oceniane; niższe numery pierwsze.

Pole wyszukiwania nad tabelą etykiet filtruje etykiety wybranego modelu.

### Edycja etykiety

Kliknij ikonę pióra w wierszu etykiety, aby otworzyć okno edycji. Oferuje ono **Next model** i **Document Type**; ustaw jedno z nich, ponieważ okno wymaga modelu następnego albo typu dokumentu. Kliknij **Save**, aby zastosować zmianę.

## Powiązane strony

* [AI Table](../../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [Structured Output dla tabel](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)
* [AI Model](ai-model.md) – sześć poziomów ekstrakcji i sposób, w jaki dostawca dostaje własny model
* [Auto Extract Tax Code](auto-extract-tax-code.md)
* [Table Extraction for Costing Element](table-extraction-for-costing-element.md)
* [OCR Settings](../ocr-settings.md)
