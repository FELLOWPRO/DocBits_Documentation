# Klasyfikacja i ekstrakcja

## Przegląd

Ustawienia na stronie **Klasyfikacja i ekstrakcja** określają, jak DocBits rozpoznaje typ dokumentu i odczytuje wartości pól oraz tabele. Administratorzy używają tej strony do dostrajania podziału dokumentów, ekstrakcji tabel, porównywania kwot i automatycznego przypisywania typu dokumentu dla całej organizacji. Zmiany dotyczą dokumentów przetwarzanych później.

W tych ustawieniach możesz:

* Sterować tym, jak przesyłane dokumenty są **dzielone** i ile stron jest przetwarzanych
* Konfigurować **formatowanie kwot** na potrzeby porównywania kwot
* Skonfigurować **ekstrakcję tabeli**, w tym model AI używany dla poszczególnych dostawców
* Przełączać przetwarzanie nieobsługiwanych plików **ZUGFeRD**
* Definiować **reguły klasyfikacji**, które automatycznie przypisują typ dokumentu
* Przeglądać **Modele AI** i ich wytrenowane etykiety

Strona ma zakładki **Ogólny** i **Zasady klasyfikacji**, a także **Modele AI**, gdy moduł modeli i etykiet jest włączony dla Twojej organizacji. Własne modele klasyfikacji i etykiety w **Modele AI** są oddzielone od selektora poziomu ekstrakcji w **Ogólny → Ekstrakcja**.

| Zakładka | Zawartość |
|---|---|
| Ogólny | Podział dokumentów, Przetwarzanie dokumentów, Formatowanie kwoty, Ekstrakcja, Dokument elektroniczny |
| Zasady klasyfikacji | Reguły regex, które klasyfikują dokumenty po nazwie źródła |
| Modele AI | Własne wytrenowane modele z ich etykietami, typami dokumentów i priorytetem |

## Jak otworzyć ustawienia klasyfikacji i ekstrakcji <a href="#dostep-do-ustawien-classification-and-extraction" id="dostep-do-ustawien-classification-and-extraction"></a>

Przejdź do **Ustawienia** → **Przetwarzanie dokumentów** → **Klasyfikacja i ekstrakcja**.

## Które ustawienie działa na którym etapie procesu?

<figure><img src="../../../../.gitbook/assets/classify-processchart-pl-1231.png" alt="Cztery etapy przetwarzania dokumentu od odczytu danych wejściowych po kontrolę wyniku."><figcaption><p>DocBits rozpoznaje typ dokumentu i odczytuje dane. Przy kontroli wyniku sprawdź osobno źródła wartości w nagłówku i w tabeli.</p></figcaption></figure>

Klasyfikacja odpowiada na pytanie **„Co to za dokument?”**. Ekstrakcja odpowiada na pytanie **„Jakie wartości zawiera?”**. Ustawienia na tej stronie wpływają na różne punkty przetwarzania i nie należy ich rozumieć jako pojedynczego przełącznika AI.

1. **Przygotuj dane wejściowe:** W przypadku plików PDF można użyć istniejącego tekstu lub OCR; obsługiwane dokumenty elektroniczne mogą dostarczyć wartości strukturalne. Aktywowany podział może rozdzielić przychodzący dokument na podstawie skonfigurowanych kryteriów kodu kreskowego lub QR.
2. **Określ typ dokumentu:** Reguły klasyfikacji i modele przypisują dokumenty do typu, a w razie potrzeby do podtypu. To przypisanie należy odróżnić od późniejszej ekstrakcji pól i tabel.
3. **Wyodrębnij wartości:** Tabele mogą podążać różnymi ścieżkami w zależności od konfiguracji i obowiązujących zapisanych reguł. Pola nagłówka mają własne wskaźniki źródła. Sam wybrany model AI nie wyjaśnia więc wartości każdego wiersza lub pola.
4. **Prześledź wynik:** Na ekranie walidacji sprawdź, która zakładka tabeli zawiera wiersze i jaki wskaźnik źródła ma pole nagłówka. Jeśli brakuje etapu przetwarzania, przed zmianą ustawień przeczytaj dzienniki dokumentu.

### Rozróżnij ścieżkę reguły od ścieżki AI

Odpowiednie zapisane reguły tabel mogą określać ekstrakcję tabeli dla danego szablonu lub dostawcy. Bez odpowiednich reguł można użyć ścieżki AI, gdy ekstrakcja tabeli AI jest aktywna. Poszczególne kolumny mogą mieć własne opcje AI. Pole nagłówka wypełnione przez AI nie oznacza, że tabela również została wyodrębniona przez AI; pola nagłówka i tabele są rozstrzygane osobno.

Przewodnik diagnostyczny [Która ścieżka ekstrakcji została wykorzystana?](../../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) objaśnia zakładki, identyfikatory źródeł i protokoły. Strona [AI model](ai-model.md) objaśnia standard organizacji i nadpisania związane z szablonami.

<figure><img src="../../../../.gitbook/assets/classify-overview-pl-1231.png" alt="Zakładka Ogólny z sekcjami Podział dokumentów i Przetwarzanie dokumentów."><figcaption><p>Najpierw określ, gdzie DocBits ma podzielić plik. Następnie ustal liczbę stron do przetworzenia w każdym dokumencie.</p></figcaption></figure>

## Ogólny <a href="#general" id="general"></a>

{% hint style="warning" %}
Ustawienia tutaj obowiązują dla całej organizacji i dla dokumentów przetwarzanych później. Uruchom dokument ponownie (restart), aby wyodrębnić go ze zmienionym ustawieniem.
{% endhint %}

Na karcie **Ogólny** rozwiń odpowiednią sekcję. Najpierw sprawdź, czy wybrano właściwą organizację. DocBits zapisuje większość zmian od razu. Jeśli zmienisz zawartość pola **Wzór kodu kreskowego** i pole nie jest puste, sprawdź wzór przed zapisaniem. Zmiana wersji ekstrakcji tabeli wymaga potwierdzenia.

### Podział dokumentów <a href="#document-splitting" id="document-splitting"></a>

**Podział** decyduje, czy przesyłany dokument jest dzielony na kilka dokumentów, gdy na jednej z jego stron pojawi się kod kreskowy. Lista rozwijana oferuje:

* Domyślnie DocBits przetwarza cały plik jako jeden dokument.
* **Podział według kodu kreskowego/kodu QR** – dokument jest dzielony przy każdym wykrytym kodzie kreskowym.

<figure><img src="../../../../.gitbook/assets/classify-split-pl-1231.png" alt="Podział według kodu kreskowego lub kodu QR z wybranymi typami CODE-128 i QR-CODE."><figcaption><p>Wybierz typy kodów do rozpoznania. Jeśli dokument ma być dzielony tylko przy określonych wartościach, wpisz wzór kodu kreskowego. Na ilustracji zawartość pola jest zasłonięta.</p></figcaption></figure>

Gdy wybrano **Podział według kodu kreskowego/kodu QR**, pojawiają się dwa kolejne pola:

* **Typ kodu kreskowego** – jeden lub więcej typów kodów kreskowych do wykrycia, na przykład *CODE-128* lub *QR-CODE*.
* **Wzór kodu kreskowego** – wyrażenie regularne, które musi pasować do wartości kodu kreskowego, zanim podział zostanie uruchomiony. Pozostaw je puste, aby dzielić przy dowolnym kodzie wybranych typów. Wzorzec jest walidowany przed zapisaniem; niepoprawne wyrażenie jest zgłaszane natychmiast.

Po udanym podziale dokument nadrzędny zostaje usunięty, a strony są dalej przetwarzane jako osobne dokumenty, które współdzielą ten sam batch.

<figure><img src="../../../../.gitbook/assets/anatomy-barcode-split.svg" alt="Izometryczna ilustracja ośmiu arkuszy w tacy, nad którymi skaner odczytuje kod kreskowy na arkuszu 6. Przekładki stoją przed arkuszami 3 i 6 i dzielą arkusze na trzy dokumenty, a jedna gumka recepturka obejmuje całą tacę."><figcaption><p>Przykład ze wzorcem <code>^INV\d{6}$</code>: kody na arkuszach 3 i 6 pasują i każdy z nich rozpoczyna nowy dokument, kod na arkuszu 4 nie pasuje i niczego nie dzieli, a gumka recepturka oznacza batch, który współdzielą powstałe dokumenty.</p></figcaption></figure>

### Przetwarzanie dokumentów <a href="#document-processing" id="document-processing"></a>

Pole **Strony do przetworzenia** określa, ile stron dokumentu podlega rozpoznawaniu tekstu, klasyfikacji i ekstrakcji danych.

<figure><img src="../../../../.gitbook/assets/classify-process-pl-1231.png" alt="Pole Strony do przetworzenia z wartością 10."><figcaption><p>W tym przykładzie DocBits przetwarza 10 pierwszych stron i zapisuje cały dokument. Aby przetworzyć wszystkie strony, pozostaw pole puste lub wpisz 0.</p></figcaption></figure>

* Pusta wartość lub **0** oznacza, że przetwarzane są wszystkie strony.
* Liczba *N* ogranicza OCR, klasyfikację i ekstrakcję do pierwszych *N* stron. Cały dokument jest nadal przechowywany, wyświetlany i eksportowany; strony poza limitem są pokazywane w trybie tylko do odczytu.

### Formatowanie kwoty <a href="#amount-formatting" id="amount-formatting"></a>

Dwa przełączniki kontrolują, jak kwoty są porównywane z danymi podstawowymi i zamówieniami zakupu.

<figure><img src="../../../../.gitbook/assets/classify-amount-pl-1231.png" alt="Obie opcje porównywania kwot są wyłączone."><figcaption><p>Jeśli nie włączysz zaokrąglania ani dokładnego dopasowania, DocBits zastosuje domyślną tolerancję.</p></figcaption></figure>

| Zezwalaj na zaokrąglanie | Wymagaj dokładnego dopasowania | Dozwolona różnica przy porównywaniu kwot |
| --- | --- | --- |
| wyłączone | wyłączone | ±0,05 (zachowanie domyślne) |
| włączone | wyłączone | ±0,5 |
| wyłączone | włączone | brak, kwoty muszą zgadzać się dokładnie |

Tylko jeden z dwóch przełączników może być aktywny jednocześnie; włączenie jednego wyłącza drugi. Dokładne dopasowanie wybierz tylko wtedy, gdy Twoje dane podstawowe i zamówienia zakupu mają te same kwoty co do grosza.

### Ekstrakcja tabeli <a href="#table-extraction" id="table-extraction"></a>

{% hint style="info" %}
**Warunki wstępne działającej ekstrakcji tabeli**

* Typ dokumentu ma **kolumny tabeli** (Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → [Kolumny tabeli](../../global-settings/document-types/table-columns/README.md)). Bez kolumn nie ma do czego wyodrębniać.
* Poniżej włączona jest opcja **Ekstrakcja tabeli** lub **Ekstrakcja tabeli AI**, dla całej organizacji.
* Dokument ma czytelny tekst: wykonano OCR albo dla plików PDF utworzonych cyfrowo używany jest E-Text ([Ustawienia OCR](../ocr-settings.md)).
* Szkolenie i nadpisania modelu AI działają **dla każdego układu osobno**, a nie według nazwy dostawcy. Wytrenowana tabela dotyczy wszystkich dokumentów, które DocBits przypisuje do tego układu. Zwykle pochodzą one od jednego dostawcy, ale mogą też pochodzić od innego dostawcy, który używa bardzo podobnego układu.
{% endhint %}

Tabele z dokumentów możesz wyodrębniać, włączając opcję **Ekstrakcja tabeli** lub **Ekstrakcja tabeli AI**. Wytrenowana tabela (oparta na AI lub ręczna) jest zawsze powiązana z rozpoznanym układem.

<figure><img src="../../../../.gitbook/assets/classify-table-pl-1231.png" alt="W sekcji Ekstrakcja włączono obie opcje odczytu tabel."><figcaption><p>Opcja Ekstrakcja tabeli stosuje zapisane reguły. Opcja Ekstrakcja tabeli AI pozwala odczytywać tabele za pomocą sztucznej inteligencji.</p></figcaption></figure>

**Ekstrakcja tabeli** – Włącza ekstrakcję tabeli opartą na regułach. Tabele trenuje się dla każdego układu na ekranie walidacji (widok ekstrakcji tabeli).\
Więcej o szkoleniu [tutaj](../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).

**Ekstrakcja tabeli AI** – Wykorzystuje AI do wyodrębniania tabel dowolnego dostawcy bez szkolenia. Jeśli wyniki dla jednego układu nie są wystarczająco dokładne, wytrenuj tabelę na dokumencie o tym układzie; zapisane reguły mają wtedy pierwszeństwo przed AI dla tego układu.

**Użyj wizji ekstrakcji tabeli (AI)** – Wybierz dane wejściowe dla ekstrakcji tabeli AI z listy z czterema trybami. To wybór trybu, a nie osobny przełącznik włącz/wyłącz. Zmiana wybranego trybu zapisuje ustawienie natychmiast:

* **Wyłączone (tylko tekst)** – Używany jest tylko tekst z OCR.
* **Tylko obrazy** – Odczytywany jest wyłącznie obraz strony.
* **Hybrydowe (tekst i obrazy)** – Warstwa tekstowa i obraz strony są łączone w tym samym żądaniu.
* **Auto (decydowane dla każdego dokumentu)** – DocBits wybiera dla każdego dokumentu sam tekst albo wejście hybrydowe.

<figure><img src="../../../../.gitbook/assets/classify-vision-pl-1231.png" alt="Cztery tryby odczytu tabel z wybraną opcją Wyłączone (tylko tekst)."><figcaption><p>Możesz użyć tekstu, obrazów lub obu źródeł. W trybie Auto DocBits dobiera źródło dla każdego dokumentu.</p></figcaption></figure>

**Użyj ekstrakcji strukturalnej (AI)** – Przełącznik ustawia domyślne zachowanie organizacji dla wyniku strukturalnego. Żądane kolumny zależą od trzystanowego wyboru Use AI; znaczenie mają też nadpisania szablonu i szkolenie dostawcy. Przeczytaj pełny [przewodnik po konfiguracji, podglądzie i przykładzie](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md) dla Structured Output for Tables.

<figure><img src="../../../../.gitbook/assets/structured-output-settings-pl-20261104.png" alt="Bieżące kontrolki ekstrakcji. Structured Output jest w tej istniejącej konfiguracji wyłączony, dlatego nie jest pokazywany podgląd schematu."><figcaption><p>Bieżące kontrolki ekstrakcji. Structured Output jest w tej istniejącej konfiguracji wyłączony, dlatego nie jest pokazywany podgląd schematu.</p></figcaption></figure>

**Ekstrakcja tabeli dla elementu kosztowego** – Po włączeniu DocBits może wyodrębniać elementy kosztowe z tabel na poziomie pozycji i odpowiednio je klasyfikować.\
Szczegółowe wyjaśnienie [tutaj](table-extraction-for-costing-element.md).

**Automatyczne wyodrębnianie kodu podatkowego** – Po włączeniu system automatycznie wypełnia pole **Kod podatkowy** na ekranie Validation, pod warunkiem że pole kodu podatkowego jest skonfigurowane.\
Więcej informacji o tym ustawieniu [tutaj](auto-extract-tax-code.md).

**Zapisz zasady ekstrakcji (tylko administrator)** – Tylko administratorzy mogą kliknąć *Zapisz reguły* w szkoleniu tabeli. Włącz tę opcję, gdy użytkownicy zapisują reguły, które psują ekstrakcję dostawcy.

**Wyodrębnij ukryte pola** – Pola oznaczone jako ukryte w ustawieniach pól są również wyodrębniane. Użyj tej opcji, gdy wartość jest potrzebna dla reguły lub eksportu, ale nie powinna być pokazywana na ekranie walidacji.

**Model AI** – Ustawia model organizacji dla ekstrakcji pól i tabel. Menu oferuje Full, Fast, Nexus, Nexus Flash, Auto i Auto Nexus. Sprawdź dostępność, jakość, czas działania i koszt na reprezentatywnych dokumentach. Poziom nie zawsze jest najdokładniejszy lub najszybszy dla każdego dokumentu. Nadpisania szablonów mogą zastąpić ustawienie organizacji. Tabela pod selektorem pokazuje:

* Którzy **dostawcy** używają którego modelu AI
* Czy używają ekstrakcji strukturalnej (AI) i E-Text
* Opcje usunięcia wpisu i zresetowania w ten sposób dostawcy do wartości domyślnej

To ustawienie jest szczegółowo opisane [tutaj](ai-model.md).

#### Dlaczego tabela wygląda inaczej u każdego dostawcy?

Przetwarzanie tabeli zależy od zapisanych reguł i ustawień w kontekście odpowiedniego dostawcy lub szablonu:

* **Zapisane reguły** (szkolenie tabeli): położenie tabeli i mapowanie jej kolumn w układzie tego dostawcy.
* **Tagi tabeli AI i reguły formatowania**: wskazówki zapisane przez użytkownika dla tabeli AI tego układu.
* **Model AI właściwy dla szablonu:** Wybór dokonany na ekranie walidacji jest zapisywany dla organizacji i bieżącego szablonu ekstrakcji. Nie zmienia automatycznie każdego szablonu tego samego dostawcy. Bez nadpisania używane jest obowiązujące ustawienie organizacji.

Dlatego dostawca A z zapisanymi regułami pokazuje deterministyczną tabelę w zakładce *Extracted table* na ekranie walidacji, a dostawca B bez reguł otrzymuje *AI Extracted table*. Aby dostawca B zachowywał się jak A, wytrenuj raz tabelę dostawcy B. Aby zresetować dostawcę, usuń jego reguły na ekranie walidacji albo zresetuj jego dane szkoleniowe w tabeli Model AI. Zakłada to, że DocBits przypisuje A i B do różnych układów: jeśli obaj mają wspólny układ, mają też wspólne zapisane reguły, a ich usunięcie dotyczy obu.

<a id="preference-keys"></a>

#### Klucze preferencji

Każdy przełącznik w tej sekcji jest zapisywany jako preferencja organizacji. Użyj klucza, gdy ustawiasz wartość przez API (`/preferences/set_preference`), skrypt lub DocBits MCP (`get_preference` / `set_preference`).

| Ustawienie | Klucz preferencji | Wartości | Wartość domyślna | Zakres |
|---|---|---|---|---|
| Podział | `SPLIT_DOCUMENT_ON_BARCODE` | `true` / `false` | `false` | Organizacja |
| Typ kodu kreskowego | `SPLIT_DOCUMENT_BARCODE_TYPE` | lista nazw typów kodów kreskowych | puste | Organizacja |
| Wzór kodu kreskowego | `SPLIT_DOCUMENT_BARCODE_PATTERN` | ciąg wyrażenia regularnego | puste | Organizacja |
| Strony do przetworzenia | `RESTRICT_TO_PAGES` | liczba; puste lub `0` = wszystkie strony | `150` (zobacz uwagi) | Organizacja |
| Zezwalaj na zaokrąglanie podczas porównywania kwot | `AMOUNTS_ROUNDING` | `true` / `false` | `false` | Organizacja |
| Wymagaj dokładnego dopasowania do porównania kwot | `AMOUNTS_NO_ROUNDING` | `true` / `false` | `false` | Organizacja |
| Ekstrakcja tabeli | `TABLE_EXTRACTION_SETTING` | `true` / `false` | `false` | Organizacja |
| Ekstrakcja tabeli AI | `USE_AI_TABLE_EXTRACTION` | `true` / `false` | `false` | Organizacja |
| Użyj wizji ekstrakcji tabeli (AI) | `TABLE_EXTRACTION_VISION_MODE` | `off`, `vision`, `hybrid`, `auto`; gdy nie ustawiono, tryb wyznacza starsza preferencja | puste, daje `off` (zobacz uwagi) | Organizacja |
| Wizja ekstrakcji tabeli (starszy przełącznik) | `TABLE_EXTRACTION_USE_VISION` | `true` / `false`; w praktyce oznacza `vision` | `false` | Organizacja |
| Użyj ekstrakcji strukturalnej (AI) | `USE_STRUCTURED_EXTRACTION` | `true` / `false` | wartość środowiska (zobacz uwagi) | Organizacja; możliwe nadpisanie dla układu |
| Ekstrakcja tabeli dla elementu kosztowego | `CHARGES_TABLE_EXTRACTION` | `true` / `false` | `false` | Organizacja |
| Automatyczne wyodrębnianie kodu podatkowego | `AUTO_EXTRACT_TAX_CODE` | `true` / `false` | `false` | Organizacja |
| Zapisz zasady ekstrakcji (tylko administrator) | `ONLY_ADMIN_CAN_SAVE_RULES` | `true` / `false` | `false` | Organizacja |
| Wyodrębnij ukryte pola | `EXTRACT_HIDDEN_FIELDS` | `true` / `false` | `true` | Organizacja |
| Model AI | `AI_MODEL` | nazwa poziomu: Full, Fast, Nexus, Nexus Flash, Auto, Auto Nexus (ustawiana przez selektor Model AI; zapisanymi wartościami technicznymi zarządza DocBits) | wartość środowiska (zobacz uwagi) | Organizacja; możliwe nadpisanie dla układu |
| Wersja ekstrakcji tabeli (okno potwierdzenia) | `TBL_EXT_VERSION` | ciąg wersji | – | Organizacja |
| Ustawienia OCR → Użyj danych AI dla tabel, jeśli są dostępne | `USE_AI_DATA_FOR_TABLE` | `true` / `false` | `true` | Organizacja |
| Ustawienia OCR → Użyj tekstu elektronicznego, jeśli jest dostępny | `USE_ETEXT_IF_AVAILABLE` | `true` / `false` | `true` | Organizacja; możliwe nadpisanie dla układu |

Uwagi:

* Preferencje logiczne są zapisywane jako ciągi `true` / `false`. Klucz, który nie został ustawiony, używa wartości domyślnej tego ustawienia; w interfejsie **Wyodrębnij ukryte pola** jest pokazane jako włączone, gdy nie ustawiono wartości. Nie zakładaj, że każdy brakujący klucz oznacza fałsz. W przypadku większości tych kluczy DocBits zamienia `1` lub `0` na `true` / `false`. Nie robi tego dla każdego klucza: na przykład `USE_STRUCTURED_EXTRACTION`, `EXTRACT_HIDDEN_FIELDS` i `CHARGES_TABLE_EXTRACTION` są zapisywane dokładnie tak, jak zostały wysłane. Zawsze wysyłaj `true` lub `false`.
* `RESTRICT_TO_PAGES`: dopóki organizacja nie zapisała własnej wartości, obowiązuje wartość domyślna `150` stron. Zapisana pusta wartość lub `0` oznacza wszystkie strony.
* `AI_MODEL` i `USE_STRUCTURED_EXTRACTION` nie mają stałej wartości domyślnej: dopóki organizacja nie zapisała własnej wartości, obowiązuje wartość domyślna środowiska DocBits. Strona ustawień pokazuje obowiązującą wartość. Dla nowego układu bez zapisanych reguł tabeli DocBits może automatycznie włączyć ekstrakcję strukturalną i zapisać to dla tego układu, zobacz [Structured Output dla tabel](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* Nieustawiony `TABLE_EXTRACTION_VISION_MODE` jest wyznaczany ze starszego przełącznika `TABLE_EXTRACTION_USE_VISION`: `true` daje `vision`, każda inna wartość daje `off`.
* Zmiana klucza obowiązuje dla dokumentów przetwarzanych później. Uruchom dokument ponownie, aby wyodrębnić go z nowym ustawieniem.
* `AI_MODEL`, `USE_STRUCTURED_EXTRACTION` i `USE_ETEXT_IF_AVAILABLE` można nadpisać dla pojedynczego układu: administrator otwiera dokument o tym układzie na ekranie walidacji i zmienia ustawienie w **Więcej opcji**. Nadpisanie ma wtedy pierwszeństwo przed preferencją organizacji, a dokument uruchamia się ponownie. Zobacz [Model AI dla konkretnego dostawcy](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md) i [Structured Output dla tabel](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* Przez [DocBits MCP](../../../../advanced-functions-and-tools/docbits-mcp/README.md) `get_preference` odczytuje klucz, a `set_preference` go zapisuje. Zapis wymaga uprawnień administratora organizacji.

### Dokument elektroniczny <a href="#electronic-document" id="electronic-document"></a>

**Proces nieobsługiwany ZUGFeRD PDF** – Po włączeniu nieobsługiwane wersje **ZUGFeRD** będą przetwarzane jako standardowe pliki PDF, a osadzony XML będzie ignorowany.

Listę obsługiwanych wersji **ZUGFeRD** znajdziesz [tutaj](../../global-settings/document-types/edi/zugferd/README.md).

<figure><img src="../../../../.gitbook/assets/classify-edoc-pl-1231.png" alt="Włączona opcja przetwarzania plików PDF w nieobsługiwanej wersji ZUGFeRD."><figcaption><p>Jeśli DocBits nie obsługuje danej wersji ZUGFeRD, przetwarza plik PDF i pomija osadzony plik XML.</p></figcaption></figure>

## Zasady klasyfikacji <a href="#classification-rules" id="classification-rules"></a>

Zakładka **Zasady klasyfikacji** zawiera listę reguł, które automatycznie przypisują typ dokumentu podczas przetwarzania. Każda reguła dopasowuje **wzorzec regex** do nazwy źródła dokumentu i w razie dopasowania ustawia typ dokumentu, a opcjonalnie także podtyp dokumentu.

Przełącz na tę zakładkę, klikając **Zasady klasyfikacji** na górze strony.

<figure><img src="../../../../.gitbook/assets/classify-rules-pl-1231.png" alt="Pole Szukaj według kolumny, przycisk Dodać i nagłówki tabeli reguł."><figcaption><p>Wyszukaj istniejącą regułę. Aby utworzyć nową, kliknij przycisk Dodać.</p></figcaption></figure>

Tabela ma jeden wiersz na regułę, z następującymi kolumnami:

* **Typ** – gdzie wzorzec jest stosowany. Istnieją dwa typy: **Kod kreskowy** i **E-Mail**.
* **Wzorzec** – wyrażenie regularne zapisane w regule.
* **Typ dokumentu** – typ dokumentu przypisywany, gdy wzorzec pasuje.
* **Typ dokumentu podrzędnego** – podtyp dokumentu przypisywany, gdy wzorzec pasuje.
* **Podorganizacja** – podorganizacja, do której reguła jest ograniczona. Puste pole oznacza, że reguła dotyczy wszystkich podorganizacji.
* **Akcje** – menu wiersza z akcjami *Edytuj* i *Usuń*.

Pole wyszukiwania nad tabelą filtruje wszystkie kolumny, łącznie z etykietami wyświetlanymi w kolumnach list rozwijanych.

### Dodawanie nowej reguły klasyfikacji

1.  Kliknij przycisk **Dodać** nad tabelą.

    <figure><img src="../../../../.gitbook/assets/classify-rule-pl-1231.png" alt="Puste okno Konfigurowanie reguły klasyfikacji z polem Wzorzec i przełącznikiem Pokaż pomoc."><figcaption><p>Pole Typ określa, którą nazwę źródła DocBits porówna ze wzorcem. W polu Typ dokumentu wybierz kategorię, którą DocBits przypisze po dopasowaniu.</p></figcaption></figure>
2. Wypełnij pola:
   * **Wzorzec** (wymagane) – wyrażenie regularne, którego szuka reguła.
   * **Typ** (wymagane) – **Kod kreskowy** lub **E-Mail**. Decyduje, z którą nazwą źródła wzorzec jest porównywany.
   * **Podorganizacja** *(opcjonalnie)* – ogranicza regułę do jednej podorganizacji.
   * **Typ dokumentu** – typ dokumentu przypisywany, gdy wzorzec pasuje.
   * **Typ dokumentu podrzędnego** *(opcjonalnie)* – bardziej szczegółowy typ; lista zależy od wybranego typu dokumentu. Zmiana typu dokumentu czyści podtyp dokumentu.
3.  Kliknij **Zapisz**.

Okno waliduje wzorzec przed zapisaniem. Wzorzec używany już przez inną regułę jest odrzucany z komunikatem o istniejącym wzorcu; pusty wzorzec jest odrzucany komunikatem o polu wymaganym.

#### Pomoc dotycząca wzorca

Przełącznik **Pokaż pomoc** pod polem wzorca otwiera wbudowaną ściągawkę z formatami nazw źródła, z którymi wzorzec jest porównywany:

* **O365** – `Współdzielony e-mail + Folder › Współdzielony e-mail › Folder › E-mail › Identyfikator`
* **Gmail** – `E-mail + Folder › Folder › E-mail › Identyfikator`

<figure><img src="../../../../.gitbook/assets/classify-help-pl-1231.png" alt="Kolejność pól w nazwie źródła dla O365 i Gmaila oraz przykłady wyrażeń regularnych."><figcaption><p>Sprawdź kolejność pól dla używanej usługi pocztowej. W nazwie źródła pola oddziela dwukropek.</p></figcaption></figure>

Przykłady podane w panelu:

* `.*@acme\.de.*` – dowolne źródło z tej skrzynki
* `^ap@acme\.de:.*` – konkretna skrzynka, dowolny folder

Wskazówka: zakotwicz wzorzec znakami `^` / `$`, aby dopasowanie było dokładne, escapuj kropki jako `\.` i używaj `:` jako separatora pól. Wygrywa pierwszy zestaw pól obecny w nazwie źródła.

Jeśli używasz typu **E-Mail**, wzorzec jest porównywany z nazwami skrzynki i folderu importowanego maila, a nie z treścią dokumentu.

### Edycja reguły klasyfikacji

1.  Kliknij trzy kropki w kolumnie **Akcje** reguły, którą chcesz zmienić.
2.  Wybierz **Edytuj**. Okno otwiera się z bieżącymi wartościami reguły.
3. Wprowadź zmiany we wzorcu, typie, podorganizacji, typie dokumentu lub podtypie dokumentu.
4.  Kliknij **Zapisz**.

Obowiązuje ta sama walidacja co przy dodawaniu reguły: wzorzec nie może być pusty i nie może powielać wzorca innej reguły.

### Usuwanie reguły klasyfikacji

1. Kliknij trzy kropki w kolumnie **Akcje**.
2. Wybierz **Usuń**.

Reguła zostaje natychmiast usunięta z listy. Usunięcie reguły nie zmienia dokumentów, które zostały już sklasyfikowane.

## Modele AI <a href="#ai-models" id="ai-models"></a>

Zakładka **Modele AI** pokazuje własne wytrenowane modele dostępne dla klasyfikacji dokumentów oraz ich etykiety. Pojawia się tylko wtedy, gdy moduł modeli i etykiet jest włączony dla Twojej organizacji.

<figure><img src="../../../../.gitbook/assets/classify-models-pl-1231.png" alt="Zakładka Modele AI z komunikatem „Nie znaleziono żadnego rekordu!”."><figcaption><p>Lista jest pusta, jeśli organizacja nie ma jeszcze własnych modeli klasyfikacji.</p></figcaption></figure>

Jeśli dla organizacji nie jest dostępny żaden własny model, zakładka pokazuje *Nie znaleziono żadnego rekordu!*.

### Modele

Każdy model to rozwijany wpis z:

* **nazwą modelu** oraz plakietką **Domyślny** przy modelu używanym, gdy nic innego nie ma zastosowania.
* liczbą **etykiet** wytrenowanych dla tego modelu.
* po rozwinięciu, dla każdego modelu: **Typ**, **Tylko pierwsza strona** i **Wersja**.

Pod tymi informacjami wymienione są etykiety modelu.

### Etykiety

Etykiety to elementy, których uczy się model. Każda etykieta mapuje rozpoznawany wzorzec na typ dokumentu.

* **Nazwa** – nazwa etykiety.
* **Następny model** – model, który kontynuuje przetwarzanie wyniku tej etykiety.
* **Typ dokumentu** – typ dokumentu przypisywany przez etykietę.
* **Typ dokumentu podrzędnego** – bardziej szczegółowy typ dla etykiety.
* **Priorytet** – kolejność, w jakiej etykiety są oceniane; niższe numery pierwsze.

Pole wyszukiwania nad tabelą etykiet filtruje etykiety wybranego modelu.

### Edycja etykiety

Kliknij ikonę pióra w wierszu etykiety, aby otworzyć okno edycji. Oferuje ono **Następny model** i **Typ dokumentu**; ustaw jedno z nich, ponieważ okno wymaga modelu następnego albo typu dokumentu. Kliknij **Zapisz**, aby zastosować zmianę.

## Powiązane strony

* [AI Table](../../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [Structured Output dla tabel](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)
* [Model AI](ai-model.md) – sześć poziomów ekstrakcji i sposób, w jaki dostawca dostaje własny model
* [Automatyczne wyodrębnianie kodu podatkowego](auto-extract-tax-code.md)
* [Ekstrakcja tabeli dla elementu kosztowego](table-extraction-for-costing-element.md)
* [Ustawienia OCR](../ocr-settings.md)
