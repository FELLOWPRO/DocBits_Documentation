# Niestandardowe reguły walidacji

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/custom-validation-rules/v1/pl.mp4" %}

## Przegląd

Niestandardowe reguły walidacji pozwalają administratorowi zdefiniować **własne kontrole** danych, które DocBits ekstrahuje z dokumentu — bez pisania skryptu i bez czekania na zmianę w produkcie.

Reguła odpowiada na trzy pytania:

1. **Gdzie** jest pokazywany problem? W polu nagłówka albo w komórce wiersza tabeli.
2. **Kiedy** reguła obowiązuje? Zawsze albo tylko dla dokumentów (lub wierszy), które spełniają warunek — zobacz [Warunki reguł (Applies when)](rule-conditions-applies-when.md).
3. **Co** musi być prawdą? Pole musi być wypełnione, zgodne z formatem, mieścić się w zakresie, pasować do listy, poprawnie porównywać się z innym polem albo się sumować.

Gdy kontrola się nie powiedzie, DocBits oznacza pole lub komórkę na **ekranie walidacji** i wyświetla Twoją wiadomość — dokładnie tak jak wbudowana kontrola. Przy ważności **Błąd** dokument nie może zostać zwalidowany, dopóki problem nie zostanie usunięty. Przy **Ostrzeżenie** dokument również jest wstrzymywany, ale użytkownik może go odblokować, potwierdzając wiadomość na polu, bez zmiany wartości — zobacz [Potwierdzenie ostrzeżenia na ekranie walidacji](custom-validation-rules.md#potwierdzanie-ostrzezenia-na-ekranie-walidacji).

Reguły są definiowane dla każdego **typu dokumentu** i działają na każdym dokumencie tego typu: podczas przetwarzania i przy każdym zapisie dokumentu.

Każdy, kto może otworzyć ustawienia, może czytać reguły i je testować. Tworzenie, edytowanie, aktywowanie, importowanie i usuwanie reguł wymaga **administratora organizacji**; inni użytkownicy otrzymują błąd "organization administrator required".

### Problemy, które rozwiązują

| Wymaganie biznesowe                                         | Bez niestandardowych reguł             | Z niestandardową regułą                                                                            |
| ------------------------------------------------------------ | -------------------------------------- | ------------------------------------------------------------------------------------------------- |
| Niemieckie faktury powyżej 250 EUR muszą zawierać numer identyfikacji podatkowej dostawcy | skrypt albo użytkownicy muszą o tym pamiętać | **Wymagany** dla Supplier Tax ID, _dotyczy, gdy_ pochodzenie to DE, a kwota całkowita jest większa niż 250 |
| Numery faktur danego dostawcy zawsze wyglądają jak `INV-123456`   | literówki trafiają do ERP              | **Wzór** `^INV-\d{6}$` dla Invoice Number dla tego dostawcy                                     |
| Każda pozycja towarowa musi mieć ilość większą od zera               | pozycje z ilością 0 są eksportowane    | **Zakres** (minimum 0.01) dla kolumny Quantity                                                   |
| Termin płatności nie może być wcześniejszy niż data faktury             | błędne przebiegi płatności             | **Porównaj pola**: Due Date w dniu lub po Invoice Date                                             |
| Pozycje muszą sumować się do kwoty netto                      | tylko stała wbudowana kontrola         | **Formuła** `sum(row.NET_AMOUNT) == header.total_net_amount` z własną tolerancją              |
| Dozwolone są tylko waluty znane Twojemu ERP                   | błędy eksportu w ERP                   | **Lista wartości** dla Currency                                                                    |
| Oznaczanie nietypowych wartości bez wymuszania korekty             | skrypt albo użytkownicy muszą o tym pamiętać | dowolna reguła o ważności **Ostrzeżenie** — użytkownik potwierdza wartość przyciskiem **Acknowledge**         |

## Włączanie niestandardowych reguł walidacji

Niestandardowe reguły walidacji włącza się **dla każdego typu dokumentu**. Nie ma przełącznika obejmującego całą organizację.

1. Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**.
2. Na karcie typu dokumentu kliknij ikonę **ustawień** (koło zębate).
3. Otwórz sekcję **Niestandardowe reguły walidacji** i włącz przełącznik.
4. Kliknij **Zarządzaj regułami walidacji**, aby otworzyć listę reguł.

<figure><img src="../../../../.gitbook/assets/doc-type-rule-toggles-20261207-pl.png" alt="Ustawienia układów, niestandardowych reguł walidacji i zasad transformacji"><figcaption><p>Włącz niestandardowe reguły walidacji i wybierz Zarządzaj regułami walidacji, aby otworzyć listę reguł dla tego typu dokumentu.</p></figcaption></figure>

Od tej chwili karta typu dokumentu pokazuje także link **Validation Rules** oraz link **Logs** do dzienników wykonania.

<figure><img src="../../../../.gitbook/assets/doc-types-rules-links.png" alt="The document type card with the Validation Rules link"><figcaption><p>Linki na karcie typu dokumentu</p></figcaption></figure>

{% hint style="warning" %}
**Przełącznik zmienia sposób działania kontroli kwot.** Gdy niestandardowe reguły walidacji są włączone dla typu dokumentu, kontrole kwot są wykonywane przez reguły: kontrola sum ("kwota całkowita = kwota netto + kwota podatku") wraca jako **aktywna domyślna reguła systemowa** (`totals_sum_check_us` / `totals_sum_check_eu`), więc nie musisz jej odtwarzać. Kontrole kwot i rabatów pozycji (`line_total_math*`) są domyślnymi regułami systemowymi, które są domyślnie **nieaktywne**; aktywuj tę, która pasuje do Twoich dokumentów, jeśli na niej polegasz. Zobacz [Domyślne reguły systemowe](custom-validation-rules.md#katalog-domyslnych-regul-systemowych). Wszystkie pozostałe walidacje pól (pola wymagane, formaty, dane podstawowe) nadal działają.
{% endhint %}

## Lista reguł

**Document Types → (document type) → Validation Rules** wyświetla wszystkie reguły danego typu dokumentu.

<figure><img src="../../../../.gitbook/assets/validation-rules-list-20261207.png" alt="The Custom Validation Rules list with the Field group level filter, the Import and Export buttons and the open row menu of a rule"><figcaption><p>Lista reguł: filtrowanie według poziomu i stanu, Import i Export na pasku narzędzi oraz menu wiersza z Edit, Duplicate, Export i Delete.</p></figcaption></figure>

Każda karta pokazuje nazwę i opis reguły oraz plakietki jej **poziomu** (Header / Line / Table / Field group), **ważności** (Error / Warning), **pola**, do którego przypisany jest błąd, oraz jej **źródła**. Użyj przełącznika po prawej stronie, aby aktywować lub dezaktywować regułę, oraz menu **⋮**, aby ją edytować, zduplikować, wyeksportować lub usunąć. Filtruj listę według poziomu (**All / Header / Line / Table / Field group**) i stanu (**All / Active / Inactive**) albo ją przeszukaj. Każda karta pokazuje też, kto ostatnio zmienił regułę i kiedy. Przełącznik jest zapisywany natychmiast.

Pasek narzędzi zawiera przyciski **Import** i **Eksport**. Opcja Eksport zapisuje reguły typu dokumentu do pliku. Opcja Import wczytuje taki plik do tego samego lub innego typu dokumentu albo innej organizacji. Menu **⋮** reguły oferuje także **Export** dla tej jednej reguły. Zaimportowane reguły sprawdź przyciskiem **Reguła testowa**, zanim zaczniesz na nich polegać.

### Reguły System default, Customized i Custom

| Źródło             | Co to jest                                                           | Co możesz zrobić                                                                                                                                                                                                 |
| ------------------ | -------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **System default** | Reguła dostarczana z DocBits dla wszystkich organizacji.                   | Nie można jej edytować bezpośrednio — kreator pokazuje komunikat "This is a system default rule and cannot be edited." Kliknij **Customize**, aby utworzyć własną edytowalną kopię, albo wyłącz ją, aby przestała działać w Twojej organizacji. |
| **Customized**     | Domyślna reguła systemowa, którą Twoja organizacja zmieniła lub wyłączyła. | Edytuj ją jak własną regułę. **Reset to Default** usuwa Twoją kopię i przywraca oryginał.                                                                                                                |
| **Custom**         | Reguła utworzona przez Twoją organizację.                                    | Edytuj, **Duplicate**, **Delete**.                                                                                                                                                                                |

Zmiany domyślnych reguł systemowych nigdy nie wpływają na inne organizacje.

### Katalog domyślnych reguł systemowych

DocBits dostarcza te domyślne reguły systemowe dla typu dokumentu Invoice (kilka z nich jest dostępnych także dla innych typów dokumentów, takich jak noty kredytowe). Włącz te, których potrzebujesz; Active oznacza, że reguła działa bez żadnej akcji z Twojej strony.

| Klucz reguły | Co sprawdza | Stan domyślny |
| --- | --- | --- |
| `totals_sum_check_us`, `totals_sum_check_eu` | Kwota całkowita = kwota netto + kwota podatku (tolerancja 0.05 / 0.10; pomijana dla dokumentów elektronicznych) | **Active** |
| `line_total_math`, `line_total_math_discount`, `line_total_math_discount_percent`, `line_total_math_discount_per_unit` | Suma pozycji = ilość × cena jednostkowa, z wariantami rabatu | Inactive |
| `lines_sum_matches_net` | Pozycje sumują się do kwoty netto (Warning) | Inactive |
| `de_vat_id_format`, `iban_format_sepa`, `tax_rate_allowed_de` | Format niemieckiego numeru VAT, format IBAN SEPA, dozwolone niemieckie stawki podatku | Inactive |
| `invoice_date_not_future`, `due_date_after_invoice_date` | Wiarygodność dat | Inactive |
| `line_quantity_positive` | Ilość powyżej zera w pozycjach | Inactive |

## Tworzenie reguły

Kliknij przycisk **Nowa zasada**. Kreator ma trzy kroki. **Reguła testowa** i **Zapisz** znajdują się w prawym górnym rogu. Po zapisaniu reguła jest od razu aktywna. Jeśli nie ma jeszcze działać, wyłącz ją na liście.

### Krok 1 — Nazwa i zakres

<figure><img src="../../../../.gitbook/assets/validation-rule-step1-20261207.png" alt="Step 1 of the validation rule builder with the four rule levels Header field, Table line, Whole table and Field group"><figcaption><p>Krok 1 dla reguły pola nagłówka. Cztery przyciski poziomu decydują, co reguła widzi i gdzie trafia błąd.</p></figcaption></figure>

| Ustawienie                            | Co robi                                                                                                                                                                      |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Poziom reguły**                     | Na co patrzy reguła i gdzie pokazywany jest błąd — zobacz [Poziomy reguł](custom-validation-rules.md#poziomy-regul).                                                                  |
| **Severity**                       | **Błąd** oznacza pole jako nieprawidłowe i blokuje walidację do czasu poprawienia wartości. **Ostrzeżenie** również wstrzymuje dokument, ale użytkownik może go usunąć przyciskiem **Acknowledge** na ekranie walidacji, bez zmiany wartości. |
| **Rule Name**                      | Wyświetlana na liście, w dziennikach i administratorom. Niech opisuje regułę ("Numer identyfikacji podatkowej dostawcy wymagany dla niemieckich faktur").                                                 |
| **Rule key**                       | Klucz techniczny generowany z nazwy. Pozostaje taki sam, gdy później zmienisz nazwę reguły. Kliknij ołówek, aby wybrać własny klucz przed pierwszym zapisem; potem jest on stały. |
| **Description**                    | Opcjonalne wyjaśnienie dla innych administratorów.                                                                                                                                    |
| **Table name**                     | _Tylko wiersz tabeli._ Tabela, której wiersze są sprawdzane, na przykład `INVOICE_TABLE`.                                                                                                 |
| **Attach error to field / column** | Pole (a dla wierszy tabeli — kolumna), które pokazuje błąd na ekranie walidacji.                                                                                        |
| **Log execution**                  | Zapisuje jeden wpis dziennika na każdą ocenę, wraz z informacją, dlaczego reguła miała zastosowanie lub nie. Zobacz [Dzienniki wykonania reguł](rule-execution-logs.md).                                                          |

#### Poziomy reguł

| Poziom            | Uruchamiana                                     | Błąd jest pokazywany w         | Może odczytywać                                                                         | Typowa reguła                                         |
| ---------------- | ----------------------------------------------- | --------------------------- | -------------------------------------------------------------------------------- | ---------------------------------------------------- |
| **Header field** | raz na dokument                               | polu nagłówka              | `header.*`, `doc.*`                                                              | "Numer identyfikacji podatkowej dostawcy jest wymagany dla niemieckich faktur"    |
| **Table line**   | raz dla każdego wiersza wybranej tabeli        | komórce wiersza, który nie przeszedł kontroli | `row.*` (bieżący wiersz), `header.*`, `doc.*`                                   | "Ilość musi być większa od zera"                 |
| **Whole table**  | raz na dokument, patrząc na wszystkie wiersze razem | polu nagłówka              | sumy po wierszach (`sum()`, `count()`, `min()`, `max()`), `header.*`, `doc.*` | "Kwoty netto pozycji muszą sumować się do kwoty netto" |
| **Field group**  | raz dla każdej instancji grupy pól       | instancji grupy pól    | pola grupy (`group.*`), `header.*`, `doc.*`                         | kontrola, która dotyczy każdej instancji powtarzanej grupy pól |

Reguły **Whole table** oferują wyłącznie kontrolę **Formuła**; pozostałe kontrole nie są na tym poziomie dostępne. W regule **Field group** krok 1 pokazuje selektor **Field group** (reguła jest wyświetlana z plakietką _Field group · nazwa_).

<figure><img src="../../../../.gitbook/assets/validation-rule-field-group-20261207.png" alt="Step 1 of a Field group rule with the Field group picker next to the rule name and key"><figcaption><p>Krok 1 reguły Field group: selektor Field group zastępuje pole docelowe. Selektor jest pusty, gdy żaden układ nie ma powtarzalnej grupy.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-step1-20261207.png" alt="Step 1 for a table line rule with the table name and the column that shows the error"><figcaption><p>Reguła wiersza tabeli: tabela i kolumna, która pokazuje błąd</p></figcaption></figure>

### Krok 2 — Warunki zastosowania <a id="krok-2-applies-when"></a>

Zdecyduj, czy reguła działa dla każdego dokumentu, czy tylko dla niektórych. Pozostaw puste, aby sprawdzać każdy dokument. W przeciwnym razie dodaj wiersze warunku — na przykład "Document Origin is Deutsch" i "Total Amount greater than 250" — i połącz je za pomocą **All** / **ANY** oraz zagnieżdżonych grup.

<figure><img src="../../../../.gitbook/assets/applies-when-nested-example.png" alt="An Applies when condition"><figcaption><p>Kontrola działa tylko dla niemieckich dokumentów powyżej 250 z walutą EUR lub bez waluty</p></figcaption></figure>

W przypadku reguł wiersza tabeli warunek może również korzystać z kolumn bieżącego wiersza i jest oceniany **wiersz po wierszu**: wiersze, które nie pasują, po prostu nie są sprawdzane.

<figure><img src="../../../../.gitbook/assets/applies-when-row-condition.png" alt="A row condition"><figcaption><p>Sprawdzane są tylko pozycje towarowe (wiersze z numerem pozycji)</p></figcaption></figure>

Warunki są szczegółowo wyjaśnione — każde pole, operator i reguła porównania, z wieloma przykładami — na stronie [Warunki reguł (Applies when)](rule-conditions-applies-when.md). Warunek na nagłówku lub całej tabeli może też patrzeć na tekst samego dokumentu (pola **Document text**, takie jak _Document Content_ i _First Page Content_, oznaczone jako **Slower**) — zobacz [Document text](rule-conditions-applies-when.md#document-text-doc).

### Krok 3 — Kontrola: co musi być spełnione

Wybierz jedną kontrolę. Ustawienia pod kartami zmieniają się zależnie od wybranej kontroli.

<figure><img src="../../../../.gitbook/assets/validation-rule-step3-checks-20261207-pl.png" alt="Siedem rodzajów kontroli w trzecim kroku tworzenia reguły z zaznaczoną opcją Wymagany"><figcaption><p>Wybierz opcję Wymagany, aby sprawdzić, czy pole zawiera wartość. Ta kontrola nie wymaga dodatkowych ustawień.</p></figcaption></figure>

#### Wymagany — pole musi mieć wartość <a id="required-pole-musi-miec-wartosc"></a>

Nie przechodzi, gdy pole jest puste (brak wartości lub same spacje). Brak dalszych ustawień.

Użyj razem z **Applies when**, aby uczynić pole **warunkowo** wymaganym. Pole, które musi być zawsze wypełnione, lepiej skonfigurować jako pole wymagane w ustawieniach pola.

> _Numer identyfikacji podatkowej dostawcy jest wymagany_ — dotyczy, gdy _Document Origin is Deutsch_ i _Total Amount greater than 250_.

#### Formuła — kwoty muszą się sumować <a id="formula-kwoty-musza-sie-sumowac"></a>

Porównanie arytmetyczne. Wyrażenie zawiera dokładnie **jedno** porównanie (`==`, `!=`, `>`, `>=`, `<`, `<=`); obie strony mogą używać `+ - * /`, liczb, nawiasów i odwołań do pól.

<figure><img src="../../../../.gitbook/assets/validation-rule-formula-20261207.png" alt="A Whole table rule with the Formula check, a tolerance and placeholders in the error message"><figcaption><p>Formuła całej tabeli z tolerancją i symbolami zastępczymi w komunikacie. Reguły Whole table oferują wyłącznie kontrolę Formula.</p></figcaption></figure>

* Kliknij chipy pod wyrażeniem, aby wstawić funkcje i prefiksy pól: `sum()`, `count()`, `min()`, `max()`, `default()`, `coalesce()`, `header.`, `doc.`. Podczas wpisywania nazwy pola otwiera się lista pasujących pól.
* `sum(row.NET_AMOUNT)`, `count(row.ITEM_NUMBER)`, `min(...)`, `max(...)` działają na wszystkich wierszach i są dostępne tylko na poziomie **Whole table**. `count()` liczy wiersze, w których kolumna jest wypełniona.
* `default(header.discount, 0)` używa `0`, gdy pole jest puste; `coalesce(header.a, header.b, 0)` używa pierwszej wypełnionej wartości.
* **Tolerance**: dla `==` i `!=` różnice do tej kwoty są traktowane jako równe. Użyj `0.01` lub `0.05`, aby zlikwidować zaokrąglenia. Nie ma wpływu na `<`, `>`, `<=` i `>=`.
* Puste lub nieczytelne kwoty są liczone jako `0`. Dzielenie przez zero powoduje pominięcie reguły zamiast zgłoszenia błędu.
* W komunikacie o błędzie `{actual}` jest zastępowane wynikiem lewej strony, a `{expected}` wynikiem prawej strony.

Przykłady:

| Cel                                    | Poziom        | Wyrażenie                                                                 | Tolerancja |
| ------------------------------------------ | ------------ | -------------------------------------------------------------------------- | --------- |
| Sumy nagłówka są spójne               | Header field | `header.total_amount == header.total_net_amount + header.total_tax_amount` | 0.01      |
| Pozycje sumują się do kwoty netto             | Whole table  | `sum(row.NET_AMOUNT) == header.total_net_amount`                           | 0.05      |
| Kwota pozycji = ilość × cena jednostkowa        | Table line   | `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`                          | 0.01      |
| Podatek nie wyższy niż 19 % kwoty netto | Header field | `header.total_tax_amount <= header.total_net_amount * 0.19`                | –         |
| Co najmniej jedna pozycja                          | Whole table  | `count(row.ITEM_NUMBER) >= 1`                                              | 0         |

#### Wzór — zgodność z formatem / wyrażeniem regularnym <a id="pattern-zgodnosc-z-formatem-wyrazeniem-regularnym"></a>

Wartość musi pasować do **wyrażenia regularnego**. Wyrażenie przeszukuje wartość, więc zakotwicz je za pomocą `^` (początek) i `$` (koniec), gdy cała wartość musi pasować. Zaznacz **Case-insensitive match**, jeśli wielkość liter nie ma znaczenia.

| Format                                             | Wyrażenie regularne               |
| -------------------------------------------------- | -------------------------------- |
| `INV-` a po nim sześć cyfr                      | `^INV-\d{6}$`                    |
| Niemiecki numer VAT                                      | `^DE\d{9}$`                      |
| Zamówienie zakupu zaczynające się od 45 i mające 10 cyfr | `^45\d{8}$`                      |
| Tylko cyfry                                        | `^\d+$`                          |
| IBAN (kontrola przybliżona)                                 | `^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$` |

#### Zakres — między minimum a maksimum <a id="range-miedzy-minimum-a-maksimum"></a>

Wartość musi być liczbą pomiędzy **Minimum** a **Maximum** (obie włącznie). Wypełnij jedną lub obie. Wartość, która nie jest liczbą, nie przechodzi. Sformatowane kwoty, takie jak `1.234,56`, są rozpoznawane.

Same granice wpisuje się jako zwykłe liczby: opcjonalny znak i cyfry, przy czym przecinek jest akceptowany jako separator dziesiętny (`0,5`). Separatory tysięcy, wykładniki i słowa są odrzucane przy zapisie, z komunikatem, że granica nie jest liczbą. Wpisz co najmniej jedną granicę, ponieważ zakres bez minimum i maksimum nie zostanie zapisany, a minimum ustaw na wartości równej maksimum lub niższej.

<figure><img src="../../../../.gitbook/assets/validation-rule-line-range-20261207.png" alt="A table line rule with the Range check and a minimum of 0.01"><figcaption><p>Zakres tylko z minimum: ilości muszą wynosić co najmniej 0.01</p></figcaption></figure>

#### Porównaj pola — np. termin płatności ≥ data faktury <a id="compare-fields-np.-termin-platnosci-data-faktury"></a>

Porównuje wartość pola z innym polem, z **dzisiejszą datą** lub ze stałą wartością, używając operatorów _equal to_, _not equal to_, _greater than_, _less than_, _on or after (≥)_ albo _on or before (≤)_. Liczby są porównywane jako liczby, a daty jako daty.

* Due Date **on or after (≥)** Invoice Date
* Invoice Date **on or before (≤)** today — brak faktur z przyszłą datą
* Discount **less than** 100

#### Dozwolone wartości — ze stałej listy <a id="allowed-values-ze-stalej-listy"></a>

Wartość musi być jedną z wpisanych wartości, **jedna wartość w wierszu**. Opcjonalnie bez rozróżniania wielkości liter. Dobre dla krótkich, stabilnych list (`EUR`, `CHF`, `USD`).

#### Lista wartości — z nazwanej listy LOV <a id="list-of-values-z-nazwanej-listy-lov"></a>

Jak _Dozwolone wartości_, ale wartości pochodzą ze wspólnej **Lista wartości** zarządzanej w **Ustawienia → Przetwarzanie dokumentów → Lista wartości**. Wybierz listę zamiast wpisywać ją ponownie; gdy lista się zmieni, reguła używa nowych wartości (po krótkim opóźnieniu buforowania). Liczą się tylko wartości wpisów listy, nie ich etykiety.

{% hint style="info" %}
Z wyjątkiem **Wymagany**, każda kontrola **przechodzi, gdy wartość jest pusta**. Reguła Pattern na Purchase Order nie zgłasza zastrzeżeń do faktur bez zamówienia zakupu. Jeśli pusta wartość też jest problemem, dodaj regułę Required lub ogranicz regułę przez _Applies when … is not empty_.
{% endhint %}

#### Komunikat błędu i kod błędu

* **Komunikat błędu wyświetlany użytkownikowi przetwarzającemu** — tekst na ekranie walidacji. Napisz, co jest nie tak **i** co zrobić: "Brak numeru identyfikacji podatkowej dostawcy. Niemieckie faktury powyżej 250 EUR muszą go zawierać."
* **Kod błędu** — krótki kod techniczny, na przykład `REQUIRED_CONDITIONAL`, `FORMAT_MISMATCH`, `OUT_OF_RANGE`, `DATE_ORDER`, `LINES_HEADER_MISMATCH`, `VALUE_NOT_ALLOWED`. Pojawia się w eksportach i dziennikach i pozwala grupować błędy.

#### Gdy zapis pomija pole

Reguła walidacji potrzebuje pozycji na stronie dokumentu. Jeśli pole ma wartość, ale nie ma pozycji na stronie, nie da się do niego przypisać żadnej reguły — a zapis nie zgłasza wtedy zwykłego sukcesu: DocBits podaje nazwę każdego pominiętego pola i informuje, że reguła nie została dla niego zapisana.

Nadaj polu pozycję w szablonie lub w mapowaniu, a następnie zapisz regułę ponownie.

## Test reguły <a id="test-rule"></a>

Kliknij przycisk **Reguła testowa**, aby uruchomić bieżącą wersję reguły — zapisaną lub nie — na dokumencie. Wpisz identyfikator dokumentu lub przełącz na **Według dokumentu JSON** i wklej wyekstrahowane dane. **Dane nie są zapisywane**, a dokument nie jest zmieniany.

Wynik to jeden z trzech rezultatów:

| Wynik                              | Znaczenie                                                                                                              |
| ------------------------------------ | -------------------------------------------------------------------------------------------------------------------- |
| **Rule failed — error raised**       | Warunek został spełniony, a kontrola nie przeszła. Komunikat jest wyświetlany dokładnie tak, jak zobaczyłby go użytkownik.                   |
| **Rule passed**                      | Warunek został spełniony, a kontrola przeszła. Reguły wiersza tabeli pokazują wynik dla każdego wiersza ("4 of 4 checked rows passed"). |
| **Rule skipped — scope not matched** | Warunek _Applies when_ był fałszywy dla tego dokumentu, więc nic nie zostało sprawdzone i nie zgłoszono błędu.            |

<figure><img src="../../../../.gitbook/assets/validation-rule-test-failed-20261207.png" alt="Test rule dialog showing Rule failed with the configured error message"><figcaption><p>Dokument testowy nie ma numeru zamówienia zakupu: reguła nie przechodzi i pokazuje skonfigurowany komunikat.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-test-skipped-20261207.png" alt="Test rule dialog showing Rule skipped, scope not matched"><figcaption><p>Warunek Applies when nie pasuje do dokumentu testowego, więc reguła jest pomijana i nie jest zgłaszany żaden błąd.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-test.png" alt="Test rule: per-row results"><figcaption><p>Reguła wiersza tabeli raportuje każdy sprawdzony wiersz</p></figcaption></figure>

Przetestuj każdą nową regułę na co najmniej jednym dokumencie, który powinien nie przejść, jednym, który powinien przejść, i jednym, który powinien zostać pominięty.

## Kiedy reguły działają

* **Podczas przetwarzania**, razem z innymi walidacjami, po ekstrakcji i regułach transformacji.
* **Przy każdym zapisie** dokumentu na ekranie walidacji.
* **Po zmianie reguły** istniejące dokumenty **nie** są sprawdzane ponownie wszystkie naraz. Każdy dokument jest sprawdzany ponownie z nowymi regułami przy następnym zapisie lub ponownym przetworzeniu. Dokumenty już wyeksportowane nie są objęte zmianą.
* Reguły o ważności Error działają przed regułami o ważności Warning; w obrębie każdej grupy kolejność wyznacza klucz reguły. Nie ma ustawienia priorytetu. Pole pokazuje **jeden** błąd: jeśli dwie reguły nie przechodzą dla tego samego pola, wygrywa pierwsza; kolejne reguły jej nie nadpisują.
* Ostrzeżenia są zbierane osobno i nigdy nie ukrywają błędu: pole, które nie przechodzi także reguły twardej, pokazuje wyłącznie błąd i nie ma tam nic do potwierdzenia.
* Jeśli reguły nie da się ocenić — na przykład z powodu dzielenia przez zero w formule — jest pomijana. Uszkodzona reguła nigdy nie oznacza dokumentu omyłkowo jako nieprawidłowego.

## Potwierdzanie ostrzeżenia na ekranie walidacji

Reguła z ważnością **Ostrzeżenie**, która nie przechodzi, wstrzymuje dokument tak samo jak błąd: dopóki pole nie zostanie potwierdzone, dokumentu nie można zwalidować. Różnica polega na tym, co musi zrobić użytkownik.

Na ekranie walidacji komunikat reguły pojawia się pod polem wraz z przyciskiem **Acknowledge**. Jedno kliknięcie potwierdza wszystkie ostrzeżenia na tym polu bez zmiany jego wartości. Komunikat zostaje wtedy zastąpiony notatką **Acknowledged. Changing the value asks again.**

Potwierdzenie należy do wartości, dla której zostało wydane. Jeśli użytkownik zmieni wartość, wyekstrahuje ją ponownie albo pole zostanie sprawdzone ponownie z innym wynikiem, ostrzeżenie wraca i trzeba je potwierdzić jeszcze raz. Pola, które zamiast tego pokazuje błąd twardy, nie można potwierdzić — tam należy poprawić wartość.

W dokumencie tylko do odczytu przycisk nie jest wyświetlany, więc ostrzeżenie musi rozwiązać osoba, która może edytować pole.

Przycisk **Acknowledge** jest dostępny dla pól nagłówka.

## Logs

Włącz **Log execution** w regule, aby zapisywać jej oceny. Opcja jest domyślnie wyłączona. Każda ocena pojawia się wtedy w **Document Types → (document type) → Logs**, z wynikiem (**passed**, **failed** lub **skipped**), dokumentem i śladem warunku, który wyjaśnia, dlaczego. Ta sama strona pokazuje też dzienniki reguł transformacji i wyboru układu.

Wyszukuj według klucza reguły, identyfikatora reguły lub dokumentu i zawężaj listę według typu reguły, wyniku, informacji, czy reguła została wykonana, oraz zakresu dat. Filtry, kolumny, szczegóły wpisu i uwagi o rozrastaniu się tabeli opisuje strona [Dzienniki wykonania reguł](rule-execution-logs.md). Wyłącz ponownie **Log execution**, gdy skończysz analizować regułę.

## Przepisy

Skopiuj te reguły jako punkt wyjścia. Klucze pól i kolumn pochodzą ze standardowego typu dokumentu **Invoice**; dostosuj je do swoich typów dokumentów.

**1. Numer identyfikacji podatkowej dostawcy dla niemieckich faktur powyżej 250 EUR** Header field · Error · przypisz do _Supplier Tax ID_ · Applies when **All**: _Document Origin_ is _Deutsch_, _Total Amount_ greater than _250_ · Kontrola **Wymagany** · Komunikat "Brak numeru identyfikacji podatkowej dostawcy. Niemieckie faktury powyżej 250 EUR muszą go zawierać." · Kod `REQUIRED_CONDITIONAL`.

**2. Sumy nagłówka się zgadzają** (ostrzejszy wariant aktywnej reguły systemowej `totals_sum_check_*`) Header field · Error · przypisz do _Total Amount_ · zawsze · **Formuła** `header.total_amount == header.total_net_amount + header.total_tax_amount`, tolerancja `0.01` · Komunikat "Suma {actual} nie równa się kwocie netto plus podatek ({expected})."

**3. Pozycje sumują się do kwoty netto** (podobna do nieaktywnej reguły systemowej `lines_sum_matches_net`) Whole table · Error · przypisz do _Total Net Amount_ · zawsze · **Formuła** `sum(row.NET_AMOUNT) == header.total_net_amount`, tolerancja `0.05` · Komunikat "Kwoty netto pozycji sumują się do {actual}, ale kwota netto faktury wynosi {expected}." · Kod `LINES_HEADER_MISMATCH`.

**4. Ilość musi być dodatnia na pozycjach towarowych** Table line · Error · tabela `INVOICE_TABLE`, kolumna `QUANTITY` · Applies when _row.ITEM\_NUMBER_ is not empty · **Zakres** minimum `0.01` · Kod `OUT_OF_RANGE`.

**5. Kwota pozycji = ilość × cena jednostkowa** Table line · Warning · kolumna `NET_AMOUNT` · zawsze · **Formuła** `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`, tolerancja `0.01`.

**6. Format numeru faktury jednego dostawcy** Header field · Error · _Invoice Number_ · Applies when _Supplier ID_ is _20723_ · **Wzór** `^INV-\d{6}$`.

**7. Termin płatności nie wcześniejszy niż data faktury** Header field · Error · _Due Date_ · zawsze · **Porównaj pola** Due Date _on or after (≥)_ Invoice Date · Kod `DATE_ORDER`.

**8. Brak faktur z datą przyszłą** Header field · Error · _Invoice Date_ · zawsze · **Porównaj pola** Invoice Date _on or before (≤)_ today.

**9. Tylko zatwierdzone waluty (potwierdzenie zamiast korekty)** Header field · **Ostrzeżenie** · _Currency_ · zawsze · **Lista wartości** _approved\_currencies_ · Kod `VALUE_NOT_ALLOWED`. Użytkownik musi potwierdzić ostrzeżenie, zanim dokument będzie można zwalidować.

**10. Zamówienie zakupu wymagane powyżej 5,000** Header field · Error · _Purchase Order_ · Applies when _Total Amount_ greater than _5000_ · **Wymagany**.

## Najlepsze praktyki

* **Zaczynaj od ostrzeżenia.** Ponieważ zapis od razu aktywuje regułę, wybierz dla nowej reguły ważność **Ostrzeżenie**, obserwuj ją przez kilka dni (Test rule, dzienniki), a potem przełącz na **Błąd**. Użytkownicy nie są zmuszani do poprawiania wartości, ale zostają zatrzymani, dopóki nie potwierdzą każdego trafienia.
* **Jedna reguła, jeden komunikat.** Kilka małych reguł z jasnymi komunikatami jest łatwiejszych do zrozumienia niż jedna duża formuła.
* **Używaj Applies when zamiast kopii.** Jedna reguła z warunkiem jest lepsza niż pięć kopii dla pięciu dostawców.
* **Bądź tolerancyjny dla kwot.** Zawsze nadawaj formułom kwot tolerancję.
* **Nazwij reguły według reguły biznesowej**, a nie według techniki ("Termin płatności nie przed datą faktury", a nie "Reguła porównania 3").
* **Wyłącz Log execution**, gdy reguła już działa; zapisuje wpis przy każdym zapisie.

## Rozwiązywanie problemów

| Objaw                                     | Co sprawdzić                                                                                                                                      |
| ------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| Reguła nigdy nie zgłasza błędu              | Czy funkcja jest włączona dla typu dokumentu, a reguła **Active**? Użyj opcji **Reguła testowa** na dokumencie: "skipped" oznacza, że _Applies when_ był fałszywy. |
| Puste pole nie jest zgłaszane              | Tylko **Wymagany** zgłasza puste wartości. Dodaj regułę Required.                                                                                       |
| Kontrole kwot pozycji nie działają      | Domyślne reguły systemowe `line_total_math*` są domyślnie nieaktywne. Aktywuj tę, która pasuje, albo utwórz regułę Formula (przepis 5). Kontrola sum jest aktywną domyślną regułą systemową.                                                              |
| Zmieniona reguła nie ma wpływu na dokument  | Dokumenty są sprawdzane ponownie przy następnym zapisie. Zapisz dokument lub przetwórz go ponownie.                                                                       |
| Pattern dopasowuje wartości, których nie powinien      | Wzorce przeszukują wartość. Zakotwicz za pomocą `^` i `$`.                                                                                         |
| Na polu widoczny jest tylko jeden z dwóch błędów  | Pole pokazuje tylko pierwszą nieprzechodzącą regułę (błędy przed ostrzeżeniami). Przypisz jedną z reguł do innego pola albo połącz je w jedną regułę.                                      |
| W _Applies when_ brakuje kolumn tabeli | Są dostępne tylko na poziomie **Table line**.                                                                                               |
| Nie można zmienić domyślnej reguły systemowej   | Kliknij **Customize**, aby utworzyć własną kopię.                                                                                                       |

## Powiązane

* [Warunki reguł (Applies when)](rule-conditions-applies-when.md) — warunki szczegółowo
* [Reguły transformacji](transformation-rules) — popraw wartości przed ich walidacją
* [Reguły wyboru układu](layout-manager/layout-selection-rules.md) — wybierz układ, którego używa dokument
* [Ustawianie walidacji i wyniku dopasowania](fields/setting-validation-and-match-score.md) — ustawienia walidacji dla pola

**Jak uczynić numer faktury obowiązkowym?** · [Pola i reguły](../../../../practice/50-cases.md#set-3)
