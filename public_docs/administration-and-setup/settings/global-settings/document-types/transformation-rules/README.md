# Zasady transformacji

## Od wyodrębnionej wartości do późniejszej weryfikacji

<figure><img src="../../../../../.gitbook/assets/process-transformation-en-20261103.png" alt="How transformation rules work: An extracted value becomes a specifically processed value."><figcaption><p><em>Ilustracja · angielski</em> — Wyodrębniona wartość staje się wartością odpowiednio przetworzoną. Schemat jest poglądowy; o rzeczywistym zachowaniu decydują aktywne ustawienia Twojej organizacji.</p></figcaption></figure>

Transformacja zmienia istniejące dane; nie wykonuje ponownie OCR. Odczytuje wartość wejściową, sprawdza jej warunek, wykonuje skonfigurowane kroki i zapisuje wynik z powrotem. Jeśli warunek nie jest spełniony, reguła jest pomijana.

**Przykład:** Komórka tabeli danych zawiera `STK`. Mapowanie wartości, które dotyczy dostawcy, zapisuje `PCE`. Późniejszy PO matching używa następnie znormalizowanego kodu jednostki. Przetestuj też wartość, która jest już znormalizowana, oraz wartość, do której reguła nie powinna być stosowana.

1. **Wyzwalanie:** Reguły uruchamiają się po ekstrakcji oraz ponownie przy każdym zapisie dokumentu ze zmienionymi danymi ekstrakcji. Opcja **Also run after master data lookup** dodaje kolejny przebieg po wyszukiwaniu danych głównych i przed PO matching.
2. **Kolejność:** W obrębie jednego uruchomienia zakresy są przetwarzane w tej kolejności: reguły **Header field** i **Field group** razem (według priorytetu) → **Routing** → **Table rows** → **Table column**. W obrębie zakresu o kolejności decydują priorytet i klucz reguły. Uruchamiane są wszystkie pasujące reguły, jedna po drugiej; nie obowiązuje zasada „wygrywa pierwsze dopasowanie” (zobacz [Gdy kilka reguł zapisuje ten sam cel](#gdy-kilka-regul-zapisuje-ten-sam-cel)).
3. **Efekt:** Reguła tabeli danych może zmieniać lub usuwać pozycje. Może to zmienić liczbę wierszy oraz warunki wstępne dla PO matching. Zastąpienie wierszy, które zostały już dopasowane, może usunąć istniejące przypisanie.
4. **Kontrola:** Porównaj dane wejściowe, podgląd i zapisany wynik. Gdy rejestrowanie wykonania jest włączone, ślad warunku pokazuje, dlaczego reguła została zastosowana lub pominięta.

**Sprawdź powtórzenia:** Reguła nie powinna zmieniać swojej już przygotowanej wartości przy każdym zapisie. Użyj odpowiednich kroków idempotentnych, niezmienionego źródła lub zamierzonego jednorazowego wykonania. Szczegóły i przykłady znajdują się poniżej; [reguły PO matching](../more-settings/purchase-order/purchase-order-matching-rules.md) wyjaśniają późniejsze mapowanie.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules/v1/pl.mp4" %}

## Praktyczny przykład

[Poprawianie błędu OCR w numerze PO](correct-po-number-ocr-error.md): zmień dotknięty prefiks `060` na `06O`, zachowaj pozostałe znaki i sprawdź wartości, których to nie dotyczy.

## Przegląd

**Zakres:** Reguła dotyczy jednego z następujących elementów:

* **header field** (numer faktury, waluta, Supplier Tax ID …),
* **field group**: pole wewnątrz powtarzalnej grupy układu, przetwarzane raz dla każdej kopii grupy,
* **kolumny** w każdym wierszu tabeli danych (jednostka, numer pozycji, podstawa ceny …),
* **wierszy** tabeli danych (**Table rows** — wyczyszczenie ich, dodanie wiersza),
* **atrybutu dokumentu** — dziś jest nim podorganizacja, do której dokument należy (**Routing**).

Każda reguła **odczytuje** wartość, przepuszcza ją przez krótki **potok** kroków i **zapisuje** wynik z powrotem. Reguły uruchamiają się przed PO matching; dokładne przebiegi opisuje [Kiedy reguły się uruchamiają](#kiedy-reguly-sie-uruchamiaja). Jeśli reguła musi działać w ustalonej kolejności względem Validation Rules lub skryptów, najpierw sprawdź log wykonania.

Zasady transformacji zastępują większość małych skryptów, które organizacje pisały po to, by „zawsze przycinać to pole formularza”, „mapować kody jednostek tego dostawcy”, „dodawać prefiks, którego oczekuje nasz ERP” lub „scalać wiersze tego dostawcy w jeden wiersz sumy” — formularzem, podglądem na żywo i bez kodu.

### Problemy, które rozwiązują

| Wymaganie | Reguła |
| --- | --- |
| Dostawca drukuje numer faktury bez prefiksu `INV-`, którego oczekuje nasz ERP | Header field _Invoice Number_, tylko dla tego dostawcy: Trim → UPPERCASE → Affix: dodaj prefiks `INV-` |
| Dostawcy przysyłają niemieckie kody jednostek (`STK`, `Std`), a ERP oczekuje kodów UN/ECE (`PCE`, `HUR`) | Table column _UNIT_: Map values `STK → PCE`, `KG → KGM`, `Std → HUR` |
| Numery pozycji mają prefiks, na przykład `Art.-Nr. 4711` | Table column _ITEM\_NUMBER_: Affix: usuń prefiks `Art.-Nr.` |
| Identyfikatory podatkowe zawierają spacje i kropki | Header field _Supplier Tax ID_: Sanitise, zachowaj tylko znaki alfanumeryczne |
| Dostawca jest dopasowywany po sumie, a nie po pozycjach | Table rows: Clear all rows → Add a row with kwotą netto |
| Wszystkie dokumenty określonych dostawców należą do podorganizacji | Routing: ustaw podorganizację, gdy _Supplier ID is one of …_ |
| Daty muszą być zapisywane w stałym formacie w polu tekstowym | Header field: Reformat date `%d.%m.%Y` |
| Numer PO znajduje się w niewłaściwym polu formularza (na przykład w _Invoice Number_) | Header field _Purchase Order_: odczytaj z _Invoice Number_, tylko gdy _Purchase Order is empty_ |
| Numer PO ma zera wiodące lub prefiks, którego nie ma zamówienie | Header field _Purchase Order_: Trim `0` po lewej, lub Affix: usuń prefiks |
| Numery pozycji różnią się od pozycji zamówienia wielkością liter, spacjami lub prefiksami | Table column _ITEM\_NUMBER_: Affix: usuń prefiks → Sanitise → UPPERCASE |

## Włączanie zasad transformacji

Zasady transformacji są włączane **dla każdego typu dokumentu** przez **administratora organizacji**. Przełącznik jest **domyślnie wyłączony**: dopóki jest wyłączony dla typu dokumentu, żadna z jego reguł nie jest uruchamiana, nawet jeśli reguły istnieją.

1. Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**.
2. Kliknij ikonę ustawień (koło zębate) na karcie workflow typu dokumentu.
3. Otwórz **Zasady transformacji** i włącz przełącznik (dopóki tego nie zrobisz, jest wyłączony). Kliknij **Zarządzaj regułami transformacji**, aby otworzyć listę.

<figure><img src="../../../../../.gitbook/assets/doc-type-rule-toggles-20261207-pl.png" alt="Przełączniki Zarządzaj układami, Niestandardowe reguły walidacji i Zasady transformacji w ustawieniach dodatkowych typu dokumentu"><figcaption><p>Przełącznik Zasady transformacji w ustawieniach dodatkowych typu dokumentu</p></figcaption></figure>

Karta workflow typu dokumentu pokazuje teraz link **Zasady transformacji** oraz link **Logs** do dzienników wykonania.

## Lista reguł

Lista pokazuje wszystkie reguły typu dokumentu, posortowane według **priorytetu**, a następnie według nazwy. To **nie** jest kolejność, w jakiej reguły się uruchamiają: podczas przetwarzania dokumentu najpierw decyduje zakres (zobacz [Kiedy reguły się uruchamiają](#kiedy-reguly-sie-uruchamiaja)); priorytet decyduje tylko o kolejności wewnątrz zakresu.

### Co pokazuje karta reguły

* **Numer rangi i uchwyt przeciągania** po lewej (zobacz [Zmiana kolejności](#zmiana-kolejnosci)).
* **Nazwa** reguły i jednozdaniowe podsumowanie tego, co robi.
* **Etykiety**: zakres (**Header**, **Table rows**, **Table column**, **Field group**, **Routing**), liczba kroków, **once per doc** (Run only once per document), **after lookup** (Also run after master data lookup), źródło reguły (zobacz niżej), **created via assistant/MCP** (reguła została utworzona przez asystenta ustawień lub przez interfejs MCP, a nie w kreatorze) oraz **Log execution**, gdy rejestrowanie jest włączone.
* Kto zmienił regułę i kiedy.
* Przełącznik **Active**. Wyłączenie reguły zachowuje ją, ale przestaje być uruchamiana. Włączenie lub wyłączenie reguły **System default** tworzy Twoją własną jej kopię.
* Menu **⋮** z opcjami **Customize** (reguły System default), **Duplicate**, **Reset to default** (dostosowane reguły systemowe) i **Delete**.

Nad listą możesz wyszukiwać, filtrować według zakresu (**All**, **Header**, **Table**, **Column**, **Group**, **Routing**) i według **Active / Inactive** oraz używać **Export**, **Import** i **New rule**.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-list-20261207-pl.png" alt="Lista reguł transformacji typu dokumentu Faktura z filtrami, przyciskami Eksport, Import i Nowa reguła"><figcaption><p>Lista reguł transformacji z wyszukiwaniem, filtrami oraz przyciskami Eksport, Import i Nowa reguła.</p></figcaption></figure>

Reguły pochodzą z trzech źródeł, podobnie jak w Validation Rules, pokazanych w trzech kolorach z legendą: reguły **System default** dostarczane z DocBits (użyj **Customize**, aby otrzymać edytowalną kopię), **Customized** reguły systemowe (**Reset to default** przywraca oryginał) oraz utworzone przez Ciebie reguły **Custom**.

### Zmiana kolejności

Przeciągnij kartę reguły za uchwyt w nowe miejsce. DocBits zapisuje nową kolejność jako **priorytet** reguł (0, 1, 2 …); reguły o niższym numerze uruchamiają się wcześniej w obrębie swojego zakresu. Zapisywane są tylko reguły, których pozycja się zmieniła. Przeciąganie jest dostępne tylko wtedy, gdy nie jest aktywne wyszukiwanie ani filtr. Jeśli przeniesiesz regułę **System default**, DocBits najpierw tworzy Twoją własną jej kopię.

Zmieniaj kolejność świadomie, gdy dwie reguły zapisują ten sam cel (zobacz niżej).

### Eksport i import reguł

<figure><img src="../../../../../.gitbook/assets/transformation-export-picker-20261207-pl.png" alt="Selektor reguł do wyeksportowania"><figcaption><p>Selektor eksportu: wybierz reguły, które trafią do jednego pliku JSON.</p></figcaption></figure>

**Export** otwiera selektor, w którym wybierasz reguły do wyeksportowania; DocBits pobiera je jako jeden plik JSON (`transformation_rules_<document type>_<date>.json`). **Import** przyjmuje taki plik przez przeciągnięcie lub wybór pliku. Jeśli reguła o tym samym kluczu już istnieje, wybierasz sposób obsługi konfliktu:

* **Skip**: zachowaj istniejącą regułę i zignoruj importowaną.
* **Rename**: zaimportuj regułę pod nowym kluczem obok istniejącej.

Po zakończeniu importu lista wyników pokazuje dla każdej reguły, czy została **created**, **revived**, **renamed**, **skipped** czy **failed**. Użyj eksportu i importu, aby przenosić reguły między typami dokumentów lub środowiskami. Sprawdź zaimportowane reguły w podglądzie na żywo, zanim zaczniesz na nich polegać.

## Tworzenie reguły

Kliknij **New rule**. Kreator ma trzy kroki po lewej stronie i **Live preview** po prawej. U góry podsumowuje regułę w jednym zdaniu podczas jej budowania.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-scope-20261207-pl.png" alt="Karty zakresu kreatora reguł: Pole nagłówka, Wiersze tabeli, Kolumna tabeli, Grupa terenowa i Routing"><figcaption><p>Karty zakresu kreatora reguł: Pole nagłówka, Wiersze tabeli, Kolumna tabeli, Grupa terenowa i Routing.</p></figcaption></figure>

### Krok 1 — Co i gdzie

**Co zmienia ta reguła?** — zakres:

| Zakres | Zmiany | Cel | Uruchomienie |
| --- | --- | --- | --- |
| **Header field** | jedna wartość na dokument | pole formularza, np. _Invoice Number_ | raz na dokument |
| **Table rows** | całe wiersze pozycji — wyczyść je lub dodaj wiersze | tabela danych, np. `INVOICE_TABLE` | raz na dokument |
| **Table column** | wartość w każdym wierszu pozycji | tabela danych i kolumna, np. `INVOICE_TABLE` / `UNIT` | raz na wiersz |
| **Field group** | pole wewnątrz powtarzalnej grupy układu (podgrupy) | grupa pól i pole w niej; źródłem może być inne pole tej samej grupy | raz dla każdej kopii grupy |
| **Routing** | atrybut dokumentu — dziś podorganizacja | _sub-organisation_ | raz na dokument |

Przy **Field group** wybierasz też grupę w polu **Field group**; selektor jest pusty, gdy żaden układ typu dokumentu nie ma powtarzalnej grupy. Następnie wpisz **Rule Name** (z niego generowany jest **Rule key**), wybierz **Target field** / **Table name** / **Target column** i opcjonalnie **Description**. **Log execution** zapisuje jeden wpis dziennika na każde zastosowanie — przydatne podczas dostrajania reguły.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-field-group-20261207-pl.png" alt="Krok 1 kreatora reguły transformacji z wybraną kartą Grupa terenowa i selektorem Grupa terenowa"><figcaption><p>Karta Grupa terenowa w kroku 1: selektor grupy pól jest pusty, gdy żaden układ nie ma powtarzalnej grupy.</p></figcaption></figure>

### Krok 2 — Kiedy się uruchamia

* **Always** — reguła uruchamia się dla każdego dokumentu tego typu.
* **Only when…** — reguła uruchamia się tylko wtedy, gdy warunek jest spełniony, na przykład _Supplier ID is HP0000278_. W przypadku reguł **Table column** warunek może korzystać z kolumn bieżącego wiersza i jest sprawdzany wiersz po wierszu. Wszystkie pola, operatory i przykłady znajdziesz w [Rule Conditions (Applies when)](../rule-conditions-applies-when.md). Warunek może też odwoływać się do tekstu samego dokumentu (pola **Document text**, takie jak _Document Content_ i _First Page Content_, oznaczone jako **Slower**) — zobacz [Document text](../rule-conditions-applies-when.md#document-text-doc).

Dwie opcje kontrolują, jak często reguła jest stosowana:

| Opcja | Efekt |
| --- | --- |
| **Run only once per document** | Zwykle reguły uruchamiają się ponownie przy każdym zapisie. Po włączeniu tej opcji reguła jest stosowana do dokumentu **co najwyżej raz** i następnie zostaje z nim zakończona. Przebieg, w którym warunki nie są spełnione, nie jest liczony, więc reguła może jeszcze zostać zastosowana przy późniejszym zapisie. Potrzebne dla kroków, które przy każdym zapisie zmieniłyby wartość ponownie (zobacz [Idempotencja](.#uruchomienie-jednorazowe-i-idempotencja)), oraz dla reguł tabeli danych, które nie powinny ponownie odtwarzać wierszy. |
| **Also run after master data lookup** | Uruchamia regułę w dodatkowym przebiegu po uzupełnieniu danych Lookup (na przykład danych podstawowych dostawcy) i przed PO matching. Użyj tej opcji, gdy reguła potrzebuje wartości dostarczanej przez Lookup. Reguła nadal uruchamia się też na zwykłych etapach. Reguła jednorazowa z tą opcją jest wstrzymywana podczas przebiegu po ekstrakcji; jeśli Lookup zostanie pominięty, późniejszy przebieg może ją jeszcze zastosować. |

### Krok 3 — Potok

<figure><img src="../../../../../.gitbook/assets/s150-transformation-rule-pipeline.png" alt="Processing steps of a transformation rule in the English editor."><figcaption><p>Kroki przetwarzania zasady transformacji w edytorze angielskim.</p></figcaption></figure>

* **Read from** — **samo pole formularza (lub kolumna)**, albo **inne pole formularza**. Odczyt z innego pola formularza pozwala wypełnić pole formularza wartością z innego, na przykład skopiować numer zamówienia z pola tekstowego.
* **Steps** — wartość przechodzi przez kroki **od góry do dołu**; wynik jednego kroku jest wejściem następnego. Dodawaj kroki przez **+ Add a step**, zmieniaj ich kolejność strzałkami, usuwaj przez **✕**. Każdy krok pokazuje po prawej stronie wartość pośrednią próbki.
* **Write to** — cel z kroku 1. DocBits zapisuje przechowywaną wartość i automatycznie odświeża potem wartość wyświetlaną.

### Kroki

W poniższych przykładach `·` oznacza jedną spację, aby spacje na początku, na końcu i powtórzone pozostały widoczne. W DocBits wpisz rzeczywistą spację, a nie symbol `·`.

<figure><img src="../../../../../.gitbook/assets/transformation-step-menu-20261207-pl.png" alt="Menu kroków pogrupowane według przeznaczenia"><figcaption><p>Wszystkie kroki pogrupowane według przeznaczenia</p></figcaption></figure>

| Krok | Ustawienia | Przykład wejście → wyjście |
| --- | --- | --- |
| **Change case** | UPPERCASE, lowercase, Title Case, Capitalise first | `inv-4711` → `INV-4711` |
| **Trim** | strona (both, left, right); znaki (puste = białe znaki) | `··4711·` → `4711`; ze znakami `0` i stroną left: `004711` → `4711` |
| **Pad** | długość, znak wypełnienia, strona | długość 10, `0`, left: `4711` → `0000004711` |
| **Truncate** | maksymalna długość | 10: `ABCDEFGHIJKL` → `ABCDEFGHIJ` |
| **Affix** | add prefix, add suffix, strip prefix, strip suffix; tekst | dodaj prefiks `INV-`: `4711` → `INV-4711`; usuń prefiks `Art.-Nr.` : `Art.-Nr. 4711` → `4711` |
| **Sanitise** | zachowaj tylko (alphanumeric, letters, digits, alphanumeric + space) lub usuń podane znaki | zachowaj znaki alfanumeryczne: `DE 123.456.789` → `DE123456789` |
| **Take a slice** | start, długość lub koniec | start 0, długość 4: `2026-09-29` → `2026` |
| **Extract** | wzorzec, grupa przechwytywania | wzorzec `PO[- ]?(\d+)`, grupa 1: `Order PO-45001234` → `45001234` |
| **Find & replace** | wzorzec, zamień na, liczba (0 = wszystkie) | wzorzec `\s+`, zamień na jedną spację: `ACME····GmbH` → `ACME·GmbH` |
| **Map values** | mapowania (from → to), wartość przy braku dopasowania (puste = zachowaj dane wejściowe), ignore case | `STK → PCE`: `stk` → `PCE` |
| **Reformat date** | wzorzec wyjściowy (`%d.%m.%Y`, `%m/%d/%Y`, `%Y-%m-%d`, `%d %b %Y`) | `%d.%m.%Y`: `2026-09-29` → `29.09.2026` |
| **Format number** | locale (de\_DE, en\_US, en\_GB, fr\_FR), min. i max. liczba miejsc dziesiętnych | de\_DE, 2 miejsca dziesiętne: `1234.5` → `1234,50` |
| **Fix value** | wartość | zawsze zapisuje wartość, niezależnie od tego, co zawierało pole formularza |
| **Clear** | – | opróżnia pole formularza |

**Capitalise first** zmienia `hELLO wORLD` na `Hello world`; **Title Case** zmienia je na `Hello World`. Oba tryby zamieniają pozostałe litery na małe.

Reguły **Table rows** używają dwóch innych kroków, które działają na wierszach, a nie na wartościach:

| Krok | Efekt |
| --- | --- |
| **Clear all rows** | usuwa każdy wyodrębniony wiersz. Wiersze dodane przez późniejszy krok pozostają. |
| **Add a row** | dodaje jeden wiersz **po ostatnim wierszu** lub **przed pierwszym wierszem**. Dla każdej kolumny wybierz **Value** (stała wartość) lub **Field** (wartość pola formularza nagłówka). Pominięte kolumny pozostają puste. |

{% hint style="info" %}
**Reformat date** oczekuje daty w postaci, w jakiej DocBits przechowuje ją wewnętrznie (`YYYY-MM-DD`). Stosuj go do samego pola formularza, a nie do tekstu, który już zawiera sformatowaną datę.
{% endhint %}

### Live preview

Podgląd na żywo uruchamia regułę na próbce podczas jej budowania:

* **Sample input** — wpisz wartość taką, jaka przyszłaby z dokumentu. W przypadku reguł tabeli danych podaj liczbę wyodrębnionych wierszy (**Sample table**) oraz wartości pól formularza, które odczytują nowe wiersze (**Row source values**).
* **Condition values** — w przypadku reguł z warunkiem wpisz wartości pól formularza warunku. Podgląd pokazuje **Conditions match — rule runs** lub **Conditions do not match — rule is skipped**.
* Poniżej widzisz wartość po **każdym kroku** oraz wynik końcowy, który zostałby zapisany („invoice\_id → INV-230620-03A” lub „unchanged”).

**Spacje w wartościach próbki:** `·` poniżej oznacza jedną zwykłą spację. Znaczniki czynią dane wejściowe czytelnymi; w **Sample input** wpisz rzeczywiste spacje.

| Krok | Przykładowe wejście (spacje pokazane jako `·`) | Wynik |
| --- | --- | --- |
| Trim, obie strony | `··4711·` | `4711` |
| Find & replace: `\s+` na jedną spację | `ACME····GmbH` | `ACME·GmbH` |

Trim usuwa białe znaki na końcach; nie zwija spacji między słowami. W przypadku Find & replace wpisz jedną rzeczywistą spację w **Replace with**.

Podczas korzystania z podglądu nic nie jest zapisywane. Kliknij **Save**, aby zapisać regułę.

## Przykłady

### Porządkowanie numeru faktury dostawcy

Header field **Invoice Number** · tylko gdy _Supplier ID is HP0000278_ · Trim → Change case UPPERCASE → Affix dodaj prefiks `INV-`. Próbka `··230620-03a·` → `INV-230620-03A` (`·` = jedna spacja). Zobacz zrzut ekranu potoku powyżej.

### Mapowanie kodów jednostek

Table column **INVOICE\_TABLE / UNIT** · zawsze · Trim → Map values `STK → PCE`, `KG → KGM`, `Std → HUR`, **Ignore case when matching** włączone, wartość przy braku dopasowania pusta (zachowaj dane wejściowe).

<figure><img src="../../../../../.gitbook/assets/s150-transformation-column-value-map.png" alt="Value mapping for a table column in the transformation editor."><figcaption><p>Mapowanie wartości dla kolumny tabeli danych w edytorze transformacji.</p></figcaption></figure>

### Jeden wiersz sumy dla dostawcy dopasowywanego po sumie

Table rows **INVOICE\_TABLE** · tylko gdy _Supplier ID is HP0000278_ · Clear all rows → Add a row with `POSITION` = wartość `001`, `QUANTITY` = wartość `1`, `NET_AMOUNT` = pole formularza _Total Net Amount_.

<figure><img src="../../../../../.gitbook/assets/s150-transformation-add-row-columns.png" alt="Unsaved transformation step to add a table row."><figcaption><p>Niezapisany krok transformacji dodający wiersz tabeli danych.</p></figcaption></figure>

Kolejność ma znaczenie: **Clear all rows** musi występować **przed** **Add a row**. Kreator ostrzega, jeśli tak nie jest („Clear all rows runs after Add a row …”), a także ostrzega, gdy krok **Add a row** nie jest poprzedzony przez **Clear all rows**, ponieważ reguła dopisywałaby wtedy kolejną kopię wiersza przy każdym zapisie. Połącz tę regułę z regułą PO matching dopasowującą po sumie, aktywną dla dokumentów jednopozycyjnych.

### Uzupełnianie zamówienia z pola numeru faktury

Header field **Purchase Order** · tylko gdy _Purchase Order is empty_ · **Read from** _Invoice Number_ → Trim → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-po-from-invoice-number.png" alt="The rule builder for the rule that fills Purchase Order from Invoice Number, with the live preview"><figcaption><p>Reguła i jej podgląd na żywo: <code>po-4711</code> staje się <code>PO-4711</code> w <code>purchase_order</code>. Przykładowa reguła z przykładową wartością.</p></figcaption></figure>

Niektórzy dostawcy drukują numer zamówienia tam, gdzie ekstrakcja oczekuje numeru faktury. Wtedy **Invoice Number** zawiera numer PO, a **Purchase Order** jest puste, więc moduł dopasowujący zamówienia nie znajduje nic do dopasowania. Ta reguła kopiuje wartość, zanim rozpocznie się dopasowywanie. Dokument z dokładnie tym problemem może przejść z _not matched_ do _fully matched_ po zapisaniu z regułą. Reguła działa tylko wtedy, gdy **Purchase Order** jest puste, więc nigdy nie nadpisuje numeru wyodrębnionego poprawnie.

### Ujednolicanie numerów pozycji przy dopasowywaniu zamówień <a id="uporownywalnianie-numerow-pozycji-na-potrzeby-po-matching"></a>

Table column **INVOICE\_TABLE / ITEM\_NUMBER** · zawsze · Affix: usuń prefiks `Art.-Nr.` → Sanitise: zachowaj znaki alfanumeryczne → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-item-number-compare.png" alt="The rule builder for the item number rule with the live preview"><figcaption><p>Podgląd na żywo pokazuje każdy krok: <code>Art.-Nr. ab-12/3</code> staje się <code>AB123</code></p></figcaption></figure>

Jeśli faktura zawiera `Art.-Nr. ab-12/3`, a zamówienie `AB123`, wiersze nie pasują do siebie. Reguła doprowadza wartość z faktury do postaci stosowanej w zamówieniu. Sprawdź postać, której używają Twoje zamówienia, i dostosuj kroki.

### Więcej przykładów

| Cel | Zakres | Warunek | Kroki |
| --- | --- | --- | --- |
| Usuń spacje i kropki z identyfikatora podatkowego | Header _Supplier Tax ID_ | zawsze | Sanitise: zachowaj znaki alfanumeryczne |
| Usuń prefiks artykułu | Column _ITEM\_NUMBER_ | zawsze | Affix: usuń prefiks `Art.-Nr.` |
| 10-cyfrowe numery dostawców | Header _Supplier ID_ | zawsze | Trim → Pad długość 10 znakiem `0`, left |
| Wyodrębnij numer PO z tekstu referencyjnego | Header _Purchase Order_, odczyt z innego pola formularza | tylko gdy _Purchase Order is empty_ | Extract `PO[- ]?(\d+)`, grupa 1 |
| Zawsze używaj jednej waluty dla dostawcy | Header _Currency_ | tylko gdy _Supplier ID is 10040_ | Fix value `CHF` |
| Usuń błędnie wyodrębnioną wartość | Header _Discount Term_ | tylko gdy _Supplier ID is 20723_ | Clear |
| Podstawa ceny na jednostkę | Column _UNIT\_PRICE\_PER_ | tylko gdy _row.UNIT\_PRICE\_PER is empty_ | Fix value `1` |
| Kieruj dostawców do podorganizacji | Routing | _Supplier ID is one of_ `10040, 10041` | przypisz stałą podorganizację |
| Usuń zera wiodące z numeru PO | Header _Purchase Order_ | zawsze | Trim znaki `0`, strona left |
| Zachowaj tylko cyfry numeru PO | Header _Purchase Order_ | zawsze | Sanitise: zachowaj tylko cyfry (`PO-45001234` → `45001234`) |
| Skróć zbyt długie odniesienie PO | Header _Purchase Order_ | tylko gdy _Supplier ID is 20723_ | Truncate do 10 znaków |
| Dodaj do numeru PO prefiks, którego oczekuje Twój ERP | Header _Purchase Order_ | tylko gdy _Supplier ID is 10040_ | Affix: dodaj prefiks `4500` |
| Zapisuj kwoty tak, jak odczytuje je Twój ERP | Header _Total Amount_ | zawsze | Format number, locale `de_DE`, 2 miejsca dziesiętne |
| Usuń spacje wewnątrz numerów pozycji | Column _ITEM\_NUMBER_ | zawsze | Sanitise: usuń znaki (spacja) |
| Używaj wielkich liter w numerach pozycji | Column _ITEM\_NUMBER_ | zawsze | Change case UPPERCASE |
| Kieruj zamówienia z jednego zakładu do podorganizacji | Routing | _Purchase Order starts with_ `4500` | przypisz stałą podorganizację |

## Reguły Routing (podorganizacja)

Reguła **Routing** nie zmienia pola formularza. Nadaje dokumentowi atrybut, gdy jej warunki są spełnione — dziś jest nim **podorganizacja**. Wybierz **Assign a fixed sub-organisation** i wskaż ją z listy albo **Map from a field**, aby mapować wartości wyodrębnionego pola formularza na podorganizacje. Dokument należy wtedy do tej podorganizacji wraz z jej użytkownikami, uprawnieniami i ustawieniami. Wartość, która nie jest prawidłową podorganizacją, nigdy nie jest zapisywana.

## Kiedy reguły się uruchamiają

* **Podczas przetwarzania** — po ekstrakcji, z dodatkowym przebiegiem po wyszukiwaniu danych głównych dla reguł z włączoną opcją **Also run after master data lookup**. Reguła jednorazowa z tą opcją jest wstrzymywana podczas przebiegu po ekstrakcji; jeśli Lookup zostanie pominięty, późniejszy przebieg może ją jeszcze zastosować. Względna kolejność skryptów zależy od ich wyzwalacza.
* Przy **każdym zapisie** dokumentu, w którym zmieniły się wyodrębnione dane. Reguły bez **Run only once per document** są stosowane ponownie za każdym razem.
* W obrębie jednego przebiegu reguły uruchamiają się w tej kolejności: reguły **Header** i **Field group** razem (według priorytetu) → **Routing** → **Table rows** → **Table column**. Reguła kolumny stosuje się więc także do wierszy, które właśnie dodała reguła tabeli danych. W obrębie zakresu reguły uruchamiają się według priorytetu, a następnie według klucza reguły. Kolejność listy na stronie ustawień (priorytet we wszystkich zakresach) nie jest więc kolejnością uruchamiania między zakresami.

### Gdy kilka reguł zapisuje ten sam cel

DocBits nie zatrzymuje się na pierwszej pasującej regule. **Uruchamiana jest każda reguła, której warunek jest spełniony**, jedna po drugiej, i każda zapisuje swój cel. Jeśli dwie reguły zapisują to samo pole, ta uruchamiana później nadpisuje wynik wcześniejszej. Preferuj jedną regułę na cel albo ustaw priorytet (przeciąganie), tak aby reguła, która ma wygrać, uruchamiała się jako ostatnia.

### Błędy

* Jeśli warunku reguły nie da się ocenić, reguła jest traktowana jako **niepasująca** i jest pomijana; błąd jest zapisywany w logach.
* Jeśli wyrażenie regularne w kroku **Extract** lub **Find & replace** trwa zbyt długo, DocBits je zatrzymuje i pozostawia wartość **bez zmian**.

### Uruchomienie jednorazowe i idempotencja

Większość kroków daje ten sam wynik, gdy działa na własnym wyniku — przycinanie już przyciętej wartości, ponowne mapowanie `PCE`, dodawanie prefiksu, który już jest. Takie reguły mogą bezpiecznie działać przy każdym zapisie.

Obecny edytor traktuje **Take a slice**, **Extract** i **Find & replace** jako kroki zależne od pozycji i wymaga **Read from another field**, dzięki czemu ich dane wejściowe pozostają oddzielone od celu. **Run only once per document** nie znosi tego ograniczenia. Jeśli wymagane jest warunkowe zastąpienie prefiksu, użyj [dwóch kroków Affix w przykładzie dotyczącym prefiksu PO](correct-po-number-ocr-error.md).

## Zasady transformacji a PO matching

Reguły uruchamiają się **przed** PO matching, więc mogą przygotować dokładnie to, co odczytuje moduł dopasowujący:

| Moduł dopasowujący odczytuje | Reguła może | Przykład |
| --- | --- | --- |
| Numer zamówienia w nagłówku | skopiować go z innego pola formularza, wyodrębnić z tekstu, usunąć prefiksy i zera wiodące | [Uzupełnianie zamówienia z pola numeru faktury](.#uzupelnianie-zamowienia-z-pola-numeru-faktury) |
| Numery pozycji wierszy | usunąć prefiksy, usunąć znaki specjalne, ujednolicić wielkość liter | [Ujednolicanie numerów pozycji](.#uporownywalnianie-numerow-pozycji-na-potrzeby-po-matching) |
| Kody jednostek | mapować kody dostawcy na Twoje | [Mapowanie kodów jednostek](.#mapowanie-kodow-jednostek) |
| Liczbę wierszy | scalić wiersze w jeden wiersz sumy | [Jeden wiersz sumy](.#jeden-wiersz-sumy-dla-dostawcy-dopasowywanego-po-sumie) |

Reguły tabeli danych i reguły kolumn zmieniają to, co widzi moduł dopasowujący PO:

* Reguła tabeli danych, która **odtwarza** wiersze (na przykład czyści wszystkie wiersze i dodaje jeden wiersz sumy), zachowuje istniejące dopasowanie zamówienia, o ile tworzy **ponownie te same wiersze** — wartości są porównywane znaczeniowo, więc `1.0` i `1.00` to ten sam wiersz. Wiersze zachowują tożsamość, a dopasowanie przetrwa każdy zapis.
* Jeśli reguła **zastępuje lub usuwa dopasowane wiersze**, dopasowania nie można zachować. Dokument zapisuje wtedy, która reguła je usunęła, ekran Purchase Order Matching pokazuje to jako przyczynę („_The PO match could not be saved: the transformation rule "…" rebuilt the table_”) oraz administratorzy otrzymują link do reguły. **Historia dopasowań** dokumentu pokazuje krok _Transformation rules_ przed pierwszym etapem dopasowywania wraz z regułami, które zostały uruchomione.
* Liczba wierszy po zastosowaniu reguł jest tym, co liczą [warunki aktywacji](../more-settings/purchase-order/purchase-order-matching-rules.md#warunki-aktywacji) reguł dopasowujących. Reguła, która scala fakturę w **jeden** wiersz, ma sens tylko razem z regułą dopasowującą po sumie, aktywną dla dokumentów jednopozycyjnych (`[[count(table_lines)]] >= 1`).

## Logs

Gdy **Log execution** jest włączone, każde zastosowanie reguły jest zapisywane w **Document Types → (document type) → Logs**, wraz z wynikiem (applied, no change, skipped), dokumentem oraz — w przypadku reguł pominiętych — śladem warunku wyjaśniającym dlaczego. Zobacz [Rule Execution Logs](../rule-execution-logs.md) i [Odczyt śladu warunku](../rule-conditions-applies-when.md#odczyt-sladu-warunku-w-logach).

## Sprawdzone praktyki

* **Jedno zadanie na regułę.** „Porządkowanie numeru faktury” i „Mapowanie kodów jednostek” to dwie reguły, a nie jedna.
* **Buduj z podglądem na żywo**, używając rzeczywistych wartości skopiowanych z dokumentów, także nietypowych (spacje, małe litery, prefiksy).
* **Ograniczaj reguły specyficzne dla dostawcy warunkiem**, zamiast pozwalać im działać na wszystkim.
* **Preferuj kroki idempotentne.** Używaj uruchomienia jednorazowego tylko tam, gdzie jest potrzebne.
* **Obserwuj dopasowanie zamówienia** po dodaniu reguł tabeli danych; sprawdź historię dopasowań kilku dokumentów.
* **Wyłącz Log execution**, gdy reguła działa.

## Rozwiązywanie problemów

| Objaw | Co sprawdzić |
| --- | --- |
| Reguła niczego nie zmieniła | Czy jest aktywna i czy funkcja jest włączona dla tego typu dokumentu? Czy warunek jest spełniony dla tego dokumentu (dokładna wartość, z uwzględnieniem spacji i wielkości liter)? Czy reguła **run once** została już zastosowana do dokumentu? Sprawdź ślad w dzienniku. |
| Wartość zmienia się ponownie przy każdym zapisie | Sprawdź kroki i ich warunki. Kroki zależne od pozycji wymagają w obecnym edytorze osobnego pola formularza źródłowego; Run only once nie znosi tego ograniczenia. |
| Tabela danych zyskuje jeden wiersz przy każdym zapisie | Krok **Add a row** bez wcześniejszego **Clear all rows**. Dodaj najpierw krok czyszczenia albo włącz run once. |
| Dopasowanie zamówienia ginie po zapisie | Reguła tabeli danych zastąpiła dopasowane wiersze. Przyczyna na dokumencie wskazuje regułę; spraw, by reguła odtwarzała te same wiersze, albo ustaw ją na uruchomienie jednorazowe. |
| Reguła dopasowująca nigdy nie uruchamia się po transformacji | Reguła zmieniła liczbę wierszy; dostosuj warunek aktywacji reguły dopasowującej. |
| Reguła potrzebuje wartości z danych podstawowych dostawcy, ale jest ona nadal pusta | Włącz **Also run after master data lookup**. |
| Pole ma inną wartość, niż powinna zapisać reguła | Inna reguła może później zapisywać ten sam cel. Sprawdź kolejność na liście (numer rangi) i kolejność uruchamiania według zakresów; wygrywa późniejsza reguła. |
| Data nie jest przeformatowywana | Reformat date oczekuje na wejściu `YYYY-MM-DD`. |

## Powiązane

* [Rule Conditions (Applies when)](../rule-conditions-applies-when.md) — warunki szczegółowo
* [Custom Validation Rules](../custom-validation-rules.md) — sprawdzanie przekształconych wartości
* [Layout Selection Rules](../layout-manager/layout-selection-rules.md) — wybór układu używanego przez dokument
* [Purchase Order Matching Rules](../more-settings/purchase-order/purchase-order-matching-rules.md)

## Szczegółowe szkolenie praktyczne

[Zasady transformacji: przykłady praktyczne](complete-practical-guide.md) zbiera przetestowane dane wejściowe i wyniki dla każdego kroku, kontrprzykłady, ograniczenia podglądu oraz dziewięć krótkich samouczków wideo.
