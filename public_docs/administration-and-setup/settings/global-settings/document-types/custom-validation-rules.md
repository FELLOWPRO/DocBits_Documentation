# Niestandardowe reguły walidacji

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/custom-validation-rules/v1/pl.mp4" %}

## Przegląd

Niestandardowe reguły walidacji pozwalają administratorowi zdefiniować **własne kontrole** danych, które DocBits ekstrahuje z dokumentu — bez pisania skryptu i bez czekania na zmianę w produkcie.

Reguła odpowiada na trzy pytania:

1. **Gdzie** pokazać problem? W polu nagłówka albo w komórce wiersza tabeli.
2. **Kiedy** reguła obowiązuje? Zawsze albo tylko dla dokumentów (lub wierszy) spełniających warunek — zobacz [Warunki reguł (Dotyczy, gdy)](rule-conditions-applies-when.md).
3. **Co** musi być spełnione? Pole musi być wypełnione, zgodne z formatem, mieścić się w zakresie, pasować do listy, poprawnie porównywać się z innym polem albo się sumować.

Gdy kontrola się nie powiedzie, DocBits oznacza pole lub komórkę na **ekranie walidacji** i wyświetla Twój komunikat — dokładnie tak jak wbudowana kontrola. Przy ważności **Błąd** dokument nie może zostać zwalidowany, dopóki problem nie zostanie usunięty. Przy **Ostrzeżenie** dokument również jest zatrzymywany, ale użytkownik może go odblokować, potwierdzając komunikat na polu, bez zmiany wartości — zobacz [Potwierdzanie ostrzeżenia](#acknowledge).

Reguły są definiowane dla każdego **typu dokumentu** i działają na każdym dokumencie tego typu: podczas przetwarzania i przy każdym zapisie dokumentu.

Każdy, kto może otworzyć ustawienia, może czytać reguły i je testować. Tworzenie, edytowanie, aktywowanie, importowanie i usuwanie reguł wymaga **administratora organizacji**; inni użytkownicy otrzymują błąd „organization administrator required”.

### Problemy, które rozwiązują

| Wymaganie biznesowe | Bez reguł niestandardowych | Z regułą niestandardową |
| --- | --- | --- |
| Niemieckie faktury powyżej 250 EUR muszą zawierać numer identyfikacji podatkowej dostawcy | skrypt albo użytkownicy muszą o tym pamiętać | **Obowiązkowe** dla Supplier Tax ID, *dotyczy, gdy* pochodzenie to DE, a kwota całkowita jest większa niż 250 |
| Numery faktur danego dostawcy zawsze wyglądają jak `INV-123456` | literówki trafiają do ERP | **Wzór** `^INV-\d{6}$` dla Invoice Number dla tego dostawcy |
| Każda pozycja towarowa musi mieć ilość większą od zera | pozycje z ilością 0 są eksportowane | **Zakres** (minimum 0,01) dla kolumny Quantity |
| Termin płatności nie może być wcześniejszy niż data faktury | błędne przebiegi płatności | **Porównaj pola**: Due Date w dniu lub po Invoice Date |
| Pozycje muszą sumować się do kwoty netto | tylko stała wbudowana kontrola | **Formuła** `sum(row.NET_AMOUNT) == header.total_net_amount` z własną tolerancją |
| Dozwolone są tylko waluty znane Twojemu ERP | błędy eksportu w ERP | **List of Values** dla Currency |
| Informowanie użytkowników o nietypowych wartościach bez wymuszania korekty | skrypt albo użytkownicy muszą o tym pamiętać | dowolna reguła o ważności **Ostrzeżenie** — użytkownik potwierdza wartość przyciskiem **Uznawać** |

## Włączanie niestandardowych reguł walidacji

Niestandardowe reguły walidacji włącza się **dla każdego typu dokumentu**. Nie ma przełącznika obejmującego całą organizację.

1. Przejdź do **Settings → Document Processing → Document Types**.
2. Na karcie typu dokumentu kliknij ikonę **ustawień** (koło zębate).
3. Otwórz sekcję **Niestandardowe reguły walidacji** i włącz przełącznik.
4. Kliknij **Zarządzaj regułami walidacji**, aby otworzyć listę reguł.

<figure><img src="../../../../.gitbook/assets/doc-type-rule-toggles-20261207-pl.png" alt="Przełączniki Zarządzaj układami, Niestandardowe reguły walidacji i Zasady transformacji w ustawieniach dodatkowych typu dokumentu"><figcaption><p>Przełączniki Zarządzaj układami, Niestandardowe reguły walidacji i Zasady transformacji z linkami do zarządzania</p></figcaption></figure>

Od tej chwili karta typu dokumentu pokazuje także link **Validation Rules**.

<figure><img src="../../../../.gitbook/assets/validation-cvr-card-links.png" alt="Karta typu dokumentu z linkiem Reguły walidacji"><figcaption><p>Linki na karcie typu dokumentu</p></figcaption></figure>

{% hint style="warning" %}
**Przełącznik zmienia sposób działania kontroli kwot.** Gdy niestandardowe reguły walidacji są włączone dla typu dokumentu, kontrole kwot są wykonywane przez reguły: kontrola sum („kwota całkowita = kwota netto + kwota podatku”) wraca jako **aktywna domyślna reguła systemowa** (`totals_sum_check_us` / `totals_sum_check_eu`), więc nie musisz jej odtwarzać. Kontrole kwot i rabatów pozycji (`line_total_math*`) są domyślnymi regułami systemowymi, które są domyślnie **nieaktywne**; jeśli na nich polegasz, aktywuj tę, która pasuje do Twoich dokumentów. Zobacz [Katalog domyślnych reguł systemowych](custom-validation-rules.md#katalog-domyslnych-regul-systemowych). Wszystkie pozostałe walidacje pól (pola wymagane, formaty, dane podstawowe) nadal działają.
{% endhint %}

## Lista reguł

**Document Types → (typ dokumentu) → Validation Rules** wyświetla wszystkie reguły danego typu dokumentu.

<figure><img src="../../../../.gitbook/assets/validation-rules-list-20261207-pl.png" alt="Lista reguł walidacji typu dokumentu Faktura"><figcaption><p>Lista reguł walidacji typu dokumentu</p></figcaption></figure>

Każda karta pokazuje nazwę i opis reguły oraz plakietki jej **poziomu** (Header / Line / Table / Field group), **ważności** (Error / Warning), **pola**, do którego przypisany jest błąd, oraz jej **źródła**. Użyj przełącznika po prawej stronie, aby aktywować lub dezaktywować regułę, oraz menu **⋮**, aby ją edytować, zduplikować, wyeksportować lub usunąć. Listę można filtrować według poziomu (**Wszystkie / Header / Line / Table / Field group**) i stanu (**Wszystkie / Aktywne / Nieaktywne**) lub przeszukiwać. Każda karta pokazuje też, kto ostatnio zmienił regułę i kiedy. Przełącznik zapisuje się natychmiast.

Pasek narzędzi zawiera przyciski **Import** i **Export**. Eksport zapisuje reguły typu dokumentu do pliku; import wczytuje taki plik do tego samego lub innego typu dokumentu albo innej organizacji. Menu **⋮** reguły oferuje także **Export** dla tej jednej reguły. Zaimportowane reguły sprawdź przyciskiem **Test rule**, zanim na nich zaczniesz polegać.

### Reguły systemowe, dostosowane i niestandardowe

| Źródło | Co to jest | Co możesz zrobić |
| --- | --- | --- |
| **Domyślne ustawienie systemu** | Reguła dostarczana z DocBits dla wszystkich organizacji. | Nie można jej edytować bezpośrednio — kreator pokazuje komunikat „This is a system default rule and cannot be edited.” Kliknij **Customize**, aby utworzyć własną edytowalną kopię, lub wyłącz regułę, aby przestała działać w Twojej organizacji. |
| **Dostosowane** | Reguła systemowa, którą Twoja organizacja zmieniła lub wyłączyła. | Edytuj ją jak własną regułę. **Przywróć ustawienia domyślne** usuwa Twoją kopię i przywraca oryginał. |
| **Niestandardowy** | Reguła utworzona przez Twoją organizację. | Edytuj, **Duplicate**, **Usuwać**. |

Zmiany reguł systemowych nigdy nie wpływają na inne organizacje.

### Katalog domyślnych reguł systemowych

DocBits dostarcza te domyślne reguły systemowe dla typu dokumentu Faktura (kilka z nich jest dostępnych także dla innych typów dokumentów, takich jak noty kredytowe). Włącz te, których potrzebujesz; Aktywna oznacza, że reguła działa bez żadnej akcji z Twojej strony.

| Klucz reguły | Sprawdza | Stan domyślny |
| --- | --- | --- |
| `totals_sum_check_us`, `totals_sum_check_eu` | Kwota całkowita = kwota netto + kwota podatku (tolerancja 0.05 / 0.10; pomijana dla dokumentów elektronicznych) | **Aktywna** |
| `line_total_math`, `line_total_math_discount`, `line_total_math_discount_percent`, `line_total_math_discount_per_unit` | Suma pozycji = ilość × cena jednostkowa, z wariantami rabatu | Nieaktywna |
| `lines_sum_matches_net` | Pozycje sumują się do kwoty netto (Ostrzeżenie) | Nieaktywna |
| `de_vat_id_format`, `iban_format_sepa`, `tax_rate_allowed_de` | Format niemieckiego numeru VAT, format IBAN SEPA, dozwolone niemieckie stawki podatku | Nieaktywna |
| `invoice_date_not_future`, `due_date_after_invoice_date` | Wiarygodność dat | Nieaktywna |
| `line_quantity_positive` | Ilość powyżej zera w pozycjach | Nieaktywna |

## Tworzenie reguły

Kliknij **Nowa reguła**. Kreator ma trzy kroki. **Test rule** i **Save** znajdują się w prawym górnym rogu. **Save** zapisuje regułę i od razu ją aktywuje; jeśli nie ma jeszcze działać, wyłącz ją na liście.

### Krok 1 — Nazwa i zakres

<figure><img src="../../../../.gitbook/assets/validation-rule-step1-20261207-pl.png" alt="Krok 1 kreatora reguły walidacji dla reguły pola nagłówka"><figcaption><p>Krok 1 dla reguły pola nagłówka</p></figcaption></figure>

| Ustawienie | Co robi |
| --- | --- |
| **Poziom reguły** | Na co patrzy reguła i gdzie pokazywany jest błąd — zobacz [Poziomy reguł](#poziomy-regul). |
| **Ważność** | **Błąd** oznacza pole jako nieprawidłowe i blokuje walidację do czasu poprawienia wartości. **Ostrzeżenie** również zatrzymuje dokument, ale użytkownik może je usunąć przyciskiem **Uznawać** na ekranie walidacji, bez zmiany wartości. |
| **Rule Name** | Wyświetlana na liście, w logach i dla administratorów. Niech opisuje regułę („Numer identyfikacji podatkowej dostawcy wymagany dla niemieckich faktur”). |
| **Rule key** | Klucz techniczny generowany z nazwy. Pozostaje taki sam, gdy później zmienisz nazwę reguły. Kliknij ołówek, aby wybrać własny klucz przed pierwszym zapisem; potem jest on stały. |
| **Opis** | Opcjonalne wyjaśnienie dla innych administratorów. |
| **Nazwa tabeli** | *Tylko wiersz tabeli.* Tabela, której wiersze są sprawdzane, na przykład `INVOICE_TABLE`. |
| **Przypisz błąd do pola / kolumny** | Pole (a dla wierszy tabeli — kolumna), które pokazuje błąd na ekranie walidacji. |
| **Log execution** | Zapisuje jeden wpis dziennika na każdą ocenę, wraz z informacją, dlaczego reguła miała zastosowanie lub nie. Zobacz [Dzienniki wykonania reguł](rule-execution-logs.md). |

#### Poziomy reguł

| Poziom | Uruchamiana | Błąd jest pokazywany w | Może odczytywać | Typowa reguła |
| --- | --- | --- | --- | --- |
| **Pole nagłówka** | raz na dokument | polu nagłówka | `header.*`, `doc.*` | „Numer identyfikacji podatkowej dostawcy jest wymagany dla niemieckich faktur” |
| **Wiersz tabeli** | raz dla każdego wiersza wybranej tabeli | komórce wiersza, który nie przeszedł kontroli | `row.*` (bieżący wiersz), `header.*`, `doc.*` | „Ilość musi być większa od zera” |
| **Cała tabela** | raz na dokument, patrząc na wszystkie wiersze razem | polu nagłówka | sumy po wierszach (`sum()`, `count()`, `min()`, `max()`), `header.*`, `doc.*` | „Kwoty netto pozycji muszą sumować się do kwoty netto” |
| **Grupa pól** | raz dla każdej instancji grupy pól | instancji grupy pól | pola grupy (`group.*`), `header.*`, `doc.*` | kontrola, która dotyczy każdej instancji powtarzanej grupy pól |

Reguły **Cała tabela** oferują wyłącznie kontrolę **Formuła**; pozostałe kontrole nie są na tym poziomie dostępne. W regule **Grupa pól** krok 1 pokazuje selektor **Field group** (reguła jest wyświetlana z plakietką *Field group · nazwa*).

<figure><img src="../../../../.gitbook/assets/validation-rule-field-group-20261207-pl.png" alt="Krok 1 kreatora reguły walidacji z wybranym poziomem Grupa terenowa i selektorem Grupa terenowa"><figcaption><p>Reguła na poziomie Grupa terenowa: selektor Grupa terenowa w kroku 1</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-step1-20261207-pl.png" alt="Krok 1 dla reguły wiersza tabeli"><figcaption><p>Reguła wiersza tabeli: tabela i kolumna, która pokazuje błąd</p></figcaption></figure>

### Krok 2 — Dotyczy, gdy

Zdecyduj, czy reguła działa dla każdego dokumentu, czy tylko dla niektórych. Pozostaw puste, aby sprawdzać każdy dokument. W przeciwnym razie dodaj wiersze warunków — na przykład „Document Origin is Deutsch” i „Total Amount greater than 250” — i połącz je za pomocą **Wszystko** / **ANY** oraz zagnieżdżonych grup.

<figure><img src="../../../../.gitbook/assets/validation-cvr-applies-when.png" alt="Warunek Dotyczy, gdy"><figcaption><p>Kontrola działa tylko dla niemieckich dokumentów powyżej 250 z walutą EUR lub bez waluty</p></figcaption></figure>

W przypadku reguł wiersza tabeli warunek może również korzystać z kolumn bieżącego wiersza i jest oceniany **wiersz po wierszu**: wiersze, które nie pasują, po prostu nie są sprawdzane.

<figure><img src="../../../../.gitbook/assets/validation-cvr-row-condition.png" alt="Warunek wiersza"><figcaption><p>Sprawdzane są tylko pozycje towarowe (wiersze z numerem pozycji)</p></figcaption></figure>

Warunki są szczegółowo wyjaśnione — każde pole, operator i reguła porównania, z wieloma przykładami — na stronie [Warunki reguł (Dotyczy, gdy)](rule-conditions-applies-when.md).

### Krok 3 — Kontrola: co musi być spełnione

Wybierz jedną kontrolę. Ustawienia pod kartami zmieniają się zależnie od wybranej kontroli.

<figure><img src="../../../../.gitbook/assets/validation-rule-step3-checks-20261207-pl.png" alt="Krok 3 z siedmioma kontrolami, wybrana kontrola Wymagany"><figcaption><p>Siedem kontroli. Wymagany nie wymaga dalszych ustawień</p></figcaption></figure>

#### Required — pole musi mieć wartość

<figure><img src="../../../../.gitbook/assets/validation-cvr-an-required.png" alt="kontrola Required"><figcaption><p>Kontrola Required: bez dodatkowej konfiguracji</p></figcaption></figure>

Nie przechodzi, gdy pole jest puste (brak wartości lub same spacje). Brak dalszych ustawień.

Użyj razem z **Dotyczy, gdy**, aby uczynić pole **warunkowo** wymaganym. Pole, które musi być zawsze wypełnione, lepiej skonfigurować jako pole wymagane w ustawieniach pola.

> *Numer identyfikacji podatkowej dostawcy jest wymagany* — dotyczy, gdy *Document Origin is Deutsch* i *Total Amount greater than 250*.

#### Formula — kwoty muszą się sumować

Porównanie arytmetyczne. Wyrażenie zawiera dokładnie **jedno** porównanie (`==`, `!=`, `>`, `>=`, `<`, `<=`); obie strony mogą używać `+ - * /`, liczb, nawiasów i odwołań do pól.

<figure><img src="../../../../.gitbook/assets/validation-rule-formula-20261207-pl.png" alt="Kontrola Formuła w regule całej tabeli z tolerancją i komunikatem o błędzie"><figcaption><p>Formuła całej tabeli z tolerancją i symbolami zastępczymi w komunikacie</p></figcaption></figure>

* Kliknij chipy pod wyrażeniem, aby wstawić funkcje i prefiksy pól: `sum()`, `count()`, `min()`, `max()`, `default()`, `coalesce()`, `header.`, `doc.`. Podczas wpisywania nazwy pola otwiera się lista pasujących pól.
* `sum(row.NET_AMOUNT)`, `count(row.ITEM_NUMBER)`, `min(...)`, `max(...)` działają na wszystkich wierszach i są dostępne tylko na poziomie **Cała tabela**. `count()` liczy wiersze, w których kolumna jest wypełniona.
* `default(header.discount, 0)` używa `0`, gdy pole jest puste; `coalesce(header.a, header.b, 0)` używa pierwszej wypełnionej wartości.
* **Tolerancja**: dla `==` i `!=` różnice do tej kwoty są traktowane jako równe. Użyj `0.01` lub `0.05`, aby wchłonąć zaokrąglenia. Nie ma wpływu na `<`, `>`, `<=` i `>=`.
* Puste lub nieczytelne kwoty są liczone jako `0`. Dzielenie przez zero powoduje pominięcie reguły zamiast zgłoszenia błędu.
* W komunikacie o błędzie `{actual}` jest zastępowane wynikiem lewej strony, a `{expected}` wynikiem prawej strony.

Przykłady:

| Cel | Poziom | Wyrażenie | Tolerancja |
| --- | --- | --- | --- |
| Sumy nagłówka są spójne | Header field | `header.total_amount == header.total_net_amount + header.total_tax_amount` | 0.01 |
| Pozycje sumują się do kwoty netto | Whole table | `sum(row.NET_AMOUNT) == header.total_net_amount` | 0.05 |
| Kwota pozycji = ilość × cena jednostkowa | Table line | `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE` | 0.01 |
| Podatek nie wyższy niż 19 % kwoty netto | Header field | `header.total_tax_amount <= header.total_net_amount * 0.19` | – |
| Co najmniej jedna pozycja | Whole table | `count(row.ITEM_NUMBER) >= 1` | 0 |

#### Pattern — zgodność z formatem / wyrażeniem regularnym

<figure><img src="../../../../.gitbook/assets/validation-cvr-an-pattern.png" alt="kontrola Pattern"><figcaption><p>Kontrola Pattern z wyrażeniem regularnym</p></figcaption></figure>

Wartość musi pasować do **wyrażenia regularnego**. Wyrażenie przeszukuje wartość, więc zakotwicz je za pomocą `^` (początek) i `$` (koniec), gdy musi pasować cała wartość. Zaznacz **Dopasowanie bez rozróżniania wielkości liter**, jeśli wielkość liter nie ma znaczenia.

| Format | Wyrażenie regularne |
| --- | --- |
| `INV-` a po nim sześć cyfr | `^INV-\d{6}$` |
| Niemiecki numer VAT | `^DE\d{9}$` |
| Zamówienie zakupu zaczynające się od 45 i mające 10 cyfr | `^45\d{8}$` |
| Tylko cyfry | `^\d+$` |
| IBAN (kontrola przybliżona) | `^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$` |

#### Range — między wartością minimalną a maksymalną

Wartość musi być liczbą pomiędzy **Minimum** a **Maksimum** (włącznie). Wypełnij jedno lub oba. Wartość, która nie jest liczbą, nie przechodzi kontroli. Sformatowane kwoty, takie jak `1.234,56`, są rozpoznawane.

Same granice wpisuje się jako zwykłe liczby: opcjonalny znak i cyfry, przy czym przecinek jest akceptowany jako separator dziesiętny (`0,5`). Separatory tysięcy, wykładniki i słowa są odrzucane przy zapisie, z komunikatem, że granica nie jest liczbą. Wpisz co najmniej jedną granicę, ponieważ zakres bez minimum i maksimum nie zostanie zapisany, a minimum ustaw na wartość równą maksimum lub niższą.

<figure><img src="../../../../.gitbook/assets/validation-rule-line-range-20261207-pl.png" alt="Kontrola Zakres w regule wiersza tabeli"><figcaption><p>Zakres tylko z minimum: ilości muszą wynosić co najmniej 0,01</p></figcaption></figure>

#### Compare fields — np. termin płatności ≥ data faktury

<figure><img src="../../../../.gitbook/assets/validation-cvr-an-compare.png" alt="kontrola Compare fields"><figcaption><p>Compare fields: porównanie pola z innym polem, z dniem dzisiejszym lub ze stałą wartością</p></figcaption></figure>

Porównuje wartość pola z innym polem, z **dzisiejszą datą** lub ze stałą wartością, używając operatorów *równe*, *różne od*, *większe niż*, *mniejsze niż*, *w dniu lub po (≥)* albo *w dniu lub przed (≤)*. Liczby są porównywane jako liczby, a daty jako daty.

* Due Date **w dniu lub po (≥)** Invoice Date
* Invoice Date **w dniu lub przed (≤)** dzisiaj — brak faktur z datą przyszłą
* Discount **mniejszy niż** 100

#### Dozwolone wartości — ze stałej listy

<figure><img src="../../../../.gitbook/assets/validation-cvr-an-allowed.png" alt="kontrola Allowed values"><figcaption><p>Allowed values: jedna wartość w wierszu, opcjonalnie bez rozróżniania wielkości liter</p></figcaption></figure>

Wartość musi być jedną z wpisanych przez Ciebie wartości, **jedna wartość w wierszu**. Opcjonalnie bez rozróżniania wielkości liter. Dobre dla krótkich, stabilnych list (`EUR`, `CHF`, `USD`).

#### List of Values — z nazwanej listy LOV

<figure><img src="../../../../.gitbook/assets/validation-cvr-an-lov.png" alt="kontrola List of Values"><figcaption><p>List of Values: wartości pochodzą z nazwanej listy z ustawień</p></figcaption></figure>

Jak *Allowed values*, ale wartości pochodzą ze wspólnej **listy wartości** zarządzanej w **Ustawienia › Listy wartości**. Wybierz listę zamiast wpisywać ją ponownie; gdy lista się zmieni, reguła używa nowych wartości (po krótkim opóźnieniu wynikającym z buforowania). Liczą się tylko wartości wpisów listy, nie ich etykiety.

{% hint style="info" %}
Z wyjątkiem **Obowiązkowe**, każda kontrola **przechodzi, gdy wartość jest pusta**. Reguła Pattern dla zamówienia zakupu nie zgłasza zastrzeżeń do faktur bez zamówienia zakupu. Jeśli pusta wartość również stanowi problem, dodaj regułę Required lub ogranicz regułę za pomocą *Dotyczy, gdy … nie jest puste*.
{% endhint %}

#### Komunikat o błędzie i kod błędu

* **Komunikat o błędzie wyświetlany użytkownikowi przetwarzającemu** — tekst na ekranie walidacji. Napisz, co jest nie tak **i** co zrobić: „Brak numeru identyfikacji podatkowej dostawcy. Niemieckie faktury powyżej 250 EUR muszą go zawierać.”
* **Kod błędu** — krótki kod techniczny, na przykład `REQUIRED_CONDITIONAL`, `FORMAT_MISMATCH`, `OUT_OF_RANGE`, `DATE_ORDER`, `LINES_HEADER_MISMATCH`, `VALUE_NOT_ALLOWED`. Pojawia się w eksportach i logach i pozwala grupować błędy.

## Test reguły

Kliknij **Test rule**, aby uruchomić bieżącą wersję reguły — zapisaną lub nie — na dokumencie. Wpisz **ID dokumentu** lub przełącz na **Według dokumentu JSON** i wklej wyekstrahowane dane. **Nic nie jest zapisywane**, a dokument nie jest zmieniany.

Wynik to jeden z trzech rezultatów:

| Wynik | Znaczenie |
| --- | --- |
| **Reguła nie powiodła się — zgłoszony błąd** | Warunek został spełniony, a kontrola się nie powiodła. Komunikat jest wyświetlany dokładnie tak, jak zobaczyłby go użytkownik. |
| **Zasada przyjęta** | Warunek został spełniony, a kontrola zakończyła się powodzeniem. Reguły wiersza tabeli pokazują wynik dla każdego wiersza („4 of 4 checked rows passed”). |
| **Pominięto regułę — zakres nie został dopasowany** | Warunek *Dotyczy, gdy* był fałszywy dla tego dokumentu, więc nic nie sprawdzono i nie zgłoszono błędu. |

<figure><img src="../../../../.gitbook/assets/validation-rule-test-failed-20261207-pl.png" alt="Reguła testowa: reguła nie powiodła się, zgłoszony błąd"><figcaption><p>Faktura bez numeru zamówienia (purchase_order jest pusty): reguła nie powodzi się ze skonfigurowanym komunikatem</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-test-skipped-20261207-pl.png" alt="Reguła testowa: reguła pominięta, zakres nie został dopasowany"><figcaption><p>Dokument, którego warunki reguły nie spełniają: reguła jest pomijana i nie zgłasza błędu</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-test.png" alt="Test reguły: wyniki dla poszczególnych wierszy"><figcaption><p>Reguła wiersza tabeli raportuje każdy sprawdzony wiersz</p></figcaption></figure>

Przetestuj każdą nową regułę na co najmniej jednym dokumencie, który powinien nie przejść kontroli, jednym, który powinien przejść, i jednym, który powinien zostać pominięty.

## Kiedy reguły są uruchamiane

* **Podczas przetwarzania**, razem z innymi walidacjami, po ekstrakcji i regułach transformacji.
* **Przy każdym zapisie** dokumentu na ekranie walidacji.
* **Po zmianie reguły** istniejące dokumenty **nie** są sprawdzane ponownie jednocześnie. Każdy dokument jest sprawdzany ponownie z nowymi regułami przy następnym zapisie lub ponownym przetworzeniu. Dokumenty już wyeksportowane nie są objęte zmianą.
* Reguły o ważności Error są uruchamiane przed regułami o ważności Warning; w obrębie każdej grupy kolejność wyznacza klucz reguły. Nie ma ustawienia priorytetu. Pole pokazuje **jeden** błąd: jeśli dwie reguły nie przechodzą dla tego samego pola, wygrywa pierwsza; kolejne reguły jej nie nadpisują.
* Ostrzeżenia są zbierane osobno i nigdy nie ukrywają błędu: pole, które nie przechodzi także reguły twardej, pokazuje wyłącznie błąd i nie ma tam czego potwierdzać.
* Jeśli reguły nie da się ocenić — na przykład z powodu dzielenia przez zero w formule — jest pomijana. Uszkodzona reguła nigdy nie oznacza dokumentu omyłkowo jako nieprawidłowego.

## Potwierdzanie ostrzeżenia na ekranie walidacji <a id="acknowledge"></a>

Reguła o ważności **Ostrzeżenie**, która nie przechodzi, zatrzymuje dokument tak samo jak błąd: dopóki pole nie zostanie potwierdzone, dokumentu nie można zwalidować. Różnica polega na tym, co musi zrobić użytkownik.

Na ekranie walidacji komunikat reguły pojawia się pod polem wraz z przyciskiem **Uznawać**. Jedno kliknięcie potwierdza wszystkie ostrzeżenia na tym polu bez zmiany jego wartości. Komunikat zastępuje wtedy informacja **Potwierdzono. Zmiana wartości powoduje ponowne żądanie.**

Potwierdzenie dotyczy wartości, dla której zostało wydane. Jeśli użytkownik zmieni wartość, wyekstrahuje ją ponownie albo pole zostanie sprawdzone ponownie z innym wynikiem, ostrzeżenie wraca i trzeba je potwierdzić jeszcze raz. Pola z błędem twardym nie można potwierdzić — tam wartość trzeba poprawić.

W dokumencie tylko do odczytu przycisk nie jest wyświetlany, więc ostrzeżenie musi rozwiązać osoba, która może edytować pole.

Przycisk **Uznawać** jest dostępny dla pól nagłówka.

## Dzienniki <a id="logs"></a>

Włącz **Log execution** w regule, aby zapisywać jej oceny. Opcja jest domyślnie wyłączona. Każda ocena pojawia się wtedy w **Document Types → (typ dokumentu) → Logs**, z wynikiem (**passed**, **failed** lub **skipped**), dokumentem i śladem warunku, który wyjaśnia dlaczego. Ta sama strona pokazuje też dzienniki reguł transformacji i wyboru układu.

Wyszukuj według klucza reguły, identyfikatora reguły lub dokumentu i zawężaj listę według typu reguły, wyniku, tego, czy reguła została wykonana, oraz zakresu dat. Filtry, kolumny, szczegóły wpisu i uwagi o rozroście tabeli opisuje strona [Dzienniki wykonania reguł](rule-execution-logs.md). Gdy skończysz analizować regułę, wyłącz **Log execution**.

## Przepisy

Skopiuj te reguły jako punkt wyjścia. Klucze pól i kolumn pochodzą ze standardowego typu dokumentu **Invoice**; dostosuj je do swoich typów dokumentów.

**1. Numer identyfikacji podatkowej dostawcy dla niemieckich faktur powyżej 250 EUR**
Header field · Error · przypisz do *Supplier Tax ID* · Dotyczy, gdy **Wszystko**: *Document Origin* is *Deutsch*, *Total Amount* greater than *250* · Kontrola **Obowiązkowe** · Komunikat „Brak numeru identyfikacji podatkowej dostawcy. Niemieckie faktury powyżej 250 EUR muszą go zawierać.” · Kod `REQUIRED_CONDITIONAL`.

**2. Sumy nagłówka się zgadzają** (ostrzejszy wariant aktywnej reguły systemowej `totals_sum_check_*`)
Header field · Error · przypisz do *Total Amount* · zawsze · **Formuła** `header.total_amount == header.total_net_amount + header.total_tax_amount`, tolerancja `0.01` · Komunikat „Suma {actual} nie jest równa kwocie netto plus podatek ({expected}).”

**3. Pozycje sumują się do kwoty netto** (podobna do nieaktywnej reguły systemowej `lines_sum_matches_net`)
Whole table · Error · przypisz do *Total Net Amount* · zawsze · **Formuła** `sum(row.NET_AMOUNT) == header.total_net_amount`, tolerancja `0.05` · Komunikat „Kwoty netto pozycji sumują się do {actual}, ale kwota netto faktury wynosi {expected}.” · Kod `LINES_HEADER_MISMATCH`.

**4. Ilość musi być dodatnia na pozycjach towarowych**
Table line · Error · tabela `INVOICE_TABLE`, kolumna `QUANTITY` · Dotyczy, gdy *row.ITEM_NUMBER* is not empty · **Zakres** minimum `0.01` · Kod `OUT_OF_RANGE`.

**5. Kwota pozycji = ilość × cena jednostkowa**
Table line · Warning · kolumna `NET_AMOUNT` · zawsze · **Formuła** `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`, tolerancja `0.01`.

**6. Format numeru faktury jednego dostawcy**
Header field · Error · *Invoice Number* · Dotyczy, gdy *Supplier ID* is *20723* · **Wzór** `^INV-\d{6}$`.

**7. Termin płatności nie wcześniejszy niż data faktury**
Header field · Error · *Due Date* · zawsze · **Porównaj pola** Due Date *w dniu lub po (≥)* Invoice Date · Kod `DATE_ORDER`.

**8. Brak faktur z datą przyszłą**
Header field · Error · *Invoice Date* · zawsze · **Porównaj pola** Invoice Date *w dniu lub przed (≤)* dzisiaj.

**9. Tylko zatwierdzone waluty (potwierdzenie zamiast korekty)**
Header field · **Ostrzeżenie** · *Currency* · zawsze · **List of Values** *approved_currencies* · Kod `VALUE_NOT_ALLOWED`. Użytkownik musi potwierdzić ostrzeżenie, zanim dokument będzie można zwalidować.

**10. Zamówienie zakupu wymagane powyżej 5 000**
Header field · Error · *Purchase Order* · Dotyczy, gdy *Total Amount* greater than *5000* · **Obowiązkowe**.

## Dobre praktyki

* **Zacznij od ostrzeżenia.** Ponieważ zapis aktywuje regułę natychmiast, wybierz dla nowej reguły ważność **Ostrzeżenie**, obserwuj ją przez kilka dni (Test rule, logi), a następnie zmień na **Błąd**. Użytkownicy nie muszą poprawiać wartości, ale są zatrzymywani, dopóki nie potwierdzą każdego wystąpienia.
* **Jedna reguła, jeden komunikat.** Kilka małych reguł z jasnymi komunikatami jest łatwiejszych do zrozumienia niż jedna duża formuła.
* **Używaj Dotyczy, gdy zamiast kopii.** Jedna reguła z warunkiem jest lepsza niż pięć kopii dla pięciu dostawców.
* **Bądź tolerancyjny przy kwotach.** Zawsze nadawaj formułom kwotowym tolerancję.
* **Nazywaj reguły według reguły biznesowej**, a nie techniki („Termin płatności nie wcześniejszy niż data faktury”, a nie „Reguła porównania 3”).

## Rozwiązywanie problemów

| Objaw | Co sprawdzić |
| --- | --- |
| Reguła nigdy nie zgłasza błędu | Czy funkcja jest włączona dla typu dokumentu, a reguła jest **aktywna**? Uruchom **Test rule** na dokumencie: „skipped” oznacza, że *Dotyczy, gdy* było fałszywe. |
| Puste pole nie jest zgłaszane | Tylko **Obowiązkowe** zgłasza puste wartości. Dodaj regułę Required. |
| Kontrole kwot pozycji nie działają | Reguły systemowe `line_total_math*` są domyślnie nieaktywne. Aktywuj tę, która pasuje, lub utwórz regułę Formula (przepis 5). Kontrola sum jest aktywną regułą systemową. |
| Zmieniona reguła nie wpływa na dokument | Dokumenty są sprawdzane ponownie przy następnym zapisie. Zapisz lub przetwórz dokument ponownie. |
| Pattern pasuje do wartości, do których nie powinien | Wzorce przeszukują wnętrze wartości. Zakotwicz za pomocą `^` i `$`. |
| Dla pola wyświetlany jest tylko jeden z dwóch błędów | Pole pokazuje tylko pierwszą regułę, która nie przeszła (błędy przed ostrzeżeniami). Przypisz jedną z reguł do innego pola lub połącz je w jedną regułę. |
| Brakuje kolumn tabeli w *Dotyczy, gdy* | Są dostępne tylko na poziomie **Wiersz tabeli**. |
| Reguły systemowej nie można zmienić | Kliknij **Customize**, aby utworzyć własną kopię. |

## Powiązane

* [Warunki reguł (Dotyczy, gdy)](rule-conditions-applies-when.md) — szczegółowe omówienie warunków
* [Reguły transformacji](transformation-rules/) — poprawianie wartości przed ich walidacją
* [Reguły wyboru układu](layout-manager/layout-selection-rules.md) — wybór układu używanego przez dokument
* [Ustawianie walidacji i wyniku dopasowania](fields/setting-validation-and-match-score.md) — ustawienia walidacji dla każdego pola

**Jak ustawić numer faktury jako wymagany?** · [Pola i reguły](../../../../practice/50-cases.md#set-3)
