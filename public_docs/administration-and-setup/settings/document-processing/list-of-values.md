# Listy wartości

## Przegląd

Lista wartości dostarcza predefiniowane opcje dla pola, takie jak typy faktur lub waluty. Każdy wpis ma zapisaną **Wartość** i może mieć **Synonimy** oraz przetłumaczone **Etykiety**. Używaj list przy konfigurowaniu pól rozwijanych w [Polach](../global-settings/document-types/fields/) oraz w walidacji pól.

Listy i wpisy mogą być przypisane do podorganizacji. Tłumaczenia określają etykietę wyświetlaną dla danego języka; wartość techniczna pozostaje taka sama.

Zmień listę, gdy zmieniają się Twoje dane podstawowe, na przykład gdy wprowadzasz nowy typ faktury. Pola i reguły walidacji, które odwołują się do listy, odczytują jej wpisy, dlatego przed zmianą nazwy lub usunięciem wpisów sprawdź, gdzie lista jest używana.

## Jak uzyskać dostęp

Otwórz **Ustawienia → Przetwarzanie dokumentów** (grupa na pasku bocznym **Przetwarzanie dokumentów**), rozwiń **Wyszukaj dane główne** i wybierz **Listy wartości**.

Użyj pola **Wyszukaj listy** w lewym panelu, aby znaleźć listę, a następnie wybierz jej nazwę. Jej wpisy pojawią się po prawej stronie. Liczba obok nazwy listy pokazuje liczbę wczytanych wpisów. Ikona folderu z gwiazdką oznacza listę zdefiniowaną przez system.

<figure><img src="../../../.gitbook/assets/s150-list_of_values_1-pl.png" alt="Listy wartości z ukrytymi skonfigurowanymi nazwami."><figcaption><p>Znajdź i wybierz listę w lewym panelu, aby otworzyć jej wpisy. W tym przeglądzie skonfigurowane nazwy list są ukryte.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/list-of-values-toolbar-20261207-pl.png" alt="Wybrana lista Invoice Type w lewym panelu; pasek narzędzi z opcjami Sortuj według: Wartość, A-Z, Z-A, Importuj CSV i Dodaj wiersz nad tabelą z kolumnami Wartość, Podorganizacja, Synonimy, Język i Etykieta"><figcaption><p>Wybranie listy otwiera tabelę wpisów. Pasek narzędzi oferuje <strong>Sortuj według: Wartość</strong> z opcjami <strong>A-Z</strong> i <strong>Z-A</strong>, <strong>Importuj CSV</strong> oraz <strong>Dodaj wiersz</strong> (zobacz poniżej).</p></figcaption></figure>

### Tabela wpisów

Pasek narzędzi nad tabelą oferuje **Sortuj według: Wartość** z opcjami **A-Z** i **Z-A**, **Importuj CSV** oraz **Dodaj wiersz**. Tabela ma kolumny **Wartość**, **Podorganizacja**, **Synonimy**, **Język** i **Etykieta** oraz menu **Akcje** dla każdego wiersza.

- Wybierz nagłówek **Wartość**, **Podorganizacja** lub **Synonimy**, aby posortować według tej kolumny.
- Przeciągnij nagłówek kolumny, aby zmienić kolejność kolumn. Kolejność jest zapamiętywana tylko w Twojej przeglądarce, więc nie zmienia się dla innych użytkowników.
- Użyj pola wyboru w wierszu lub pola wyboru w nagłówku, aby zaznaczyć wszystkie wiersze. Po zaznaczeniu wierszy nad tabelą pojawia się przycisk kopiowania dla opcji **Duplicate**.

## Jak dodać lub usunąć listę

### Tworzenie nowej listy wartości

1. Wybierz **Nowy** nad nazwami list w lewym panelu.
2. Wpisz **Nazwa**. Nazwa może zawierać tylko litery i podkreślenia i musi być unikalna; istniejąca nazwa jest odrzucana komunikatem „Already exists”.
3. Opcjonalnie wybierz **Podorganizacje**, aby ograniczyć zakres listy. Zostaw pole puste, jeśli lista ma być dostępna dla całej organizacji.
4. Wybierz **Zapisz**, aby ją utworzyć. Zamknij okno przyciskiem **X**, aby wyjść bez tworzenia listy.

<figure><img src="../../../.gitbook/assets/dbdc-36-new-list-pl-20261031.png" alt="Nowy otwiera puste okno Utwórz nową listę z polami Nazwa i Podorganizacje oraz przyciskami X i Zapisz. Widok nie przedstawia zapisanej listy."><figcaption><p>Nowy otwiera to okno. Nazwa identyfikuje listę; Podorganizacje ograniczają jej zakres. Zapisz tworzy listę.</p></figcaption></figure>

### Jak usunąć listę

Dla listy utworzonej przez Twoją organizację otwórz menu z trzema kropkami obok jej nazwy i wybierz **Usuwać**. Okno potwierdzenia pyta, czy ją usunąć. Potwierdź tylko właściwą listę. Listy zdefiniowane przez system nie mają menu usuwania.

## Jak dodawać, edytować lub usuwać wartości z istniejącej listy

### Ręczne dodawanie wartości

1. Wybierz listę w lewym panelu.
2. Wybierz **Dodaj wiersz** nad jej tabelą. Pod tabelą otworzy się formularz **Utwórz wartości**.
3. Wpisz zapisaną **Wartość** i w razie potrzeby jej **Podorganizacja**.
4. Opcjonalnie dodaj **Synonimy**. Po każdym naciśnij **Enter**, aby stał się znacznikiem (chipem).
5. W sekcji **Tłumaczenia** wybierz **Język** i wpisz niepustą **Etykieta**. Nowy wpis wymaga co najmniej jednego uzupełnionego tłumaczenia.
6. Wybierz **Zapisz**, aby zapisać wpis, lub **Anulować**, aby zamknąć formularz bez zapisywania.

<figure><img src="../../../.gitbook/assets/dbdc-36-add-row-pl-20261031.png" alt="Dodaj wiersz otwiera Utwórz wartości pod tabelą: Wartość, Podorganizacja, Synonimy, Język, Etykieta i Dodaj tłumaczenie. Zapisz tworzy wartość; Anulować odrzuca niezapisany szkic."><figcaption><p>Dodaj wiersz otwiera formularz wpisu pod tabelą. Przed zapisaniem wpisz wartość i co najmniej jedną etykietę językową; Anulować zamyka formularz bez zapisywania wpisu.</p></figcaption></figure>

### Edycja istniejących wartości

Wybierz wiersz, aby otworzyć pod tabelą jego formularz **Edit Value**, albo użyj **Redagować** w menu **Akcje** wiersza. Zaktualizuj edytowalne pola i wybierz **Save Changes**. **Anulować** lub przycisk zamknięcia **X** w nagłówku formularza odrzuca niezapisaną zmianę. Ponowne wybranie tego samego wiersza zamyka formularz. Pola chronione pozostają tylko do odczytu; zapisana wartość może być także zablokowana, gdy istnieją już tłumaczenia.

Menu wiersza oferuje także **Duplicate**. Aby zduplikować kilka wpisów, zaznacz ich pola wyboru i użyj przycisku kopiowania nad tabelą. Duplikowanie tworzy dodatkowe wpisy.

### Usuwanie wartości

Dla wpisu utworzonego przez Twoją organizację menu **Akcje** wiersza zawiera **Usuwać**. **Usuwać** usuwa wpis natychmiast. Nie ma okna potwierdzenia ani cofania, dlatego wybieraj tę opcję tylko dla wpisu, który na pewno chcesz usunąć. (Usunięcie całej listy natomiast wymaga potwierdzenia.) Wpisy zdefiniowane przez system nie oferują tej akcji.

## Import wartości z pliku CSV

Użyj **Importuj CSV**, aby dodać lub zaktualizować wiele wpisów w wybranej liście naraz, zamiast wprowadzać je pojedynczo przez **Dodaj wiersz**. Używaj go do początkowego wczytania dużej listy danych podstawowych lub do regularnych zbiorczych aktualizacji z innego systemu.

1. Wybierz listę w lewym panelu i wybierz **Importuj CSV** na pasku narzędzi. Otworzy się okno **Importuj wartości z CSV** dla tej listy.

<figure><img src="../../../.gitbook/assets/list-of-values-import-csv-20261207-pl.png" alt="Okno Importuj wartości z CSV z linkami do przykładowych plików CSV, polami Plik, Rozgranicznik, Podorganizacja i Język kolumny label oraz przyciskami Zamknąć i Importuj CSV"><figcaption><p>Okno <strong>Importuj wartości z CSV</strong> dla wybranej listy. Nie wybrano pliku, a okno zamknięto bez importu.</p></figcaption></figure>

2. Jeśli potrzebujesz wzoru, pobierz w oknie **Przykładowy CSV: jeden język** lub **Przykładowy CSV: wiele języków**.
3. Wybierz **Plik** (plik `.csv`).
4. Ustaw **Rozgranicznik**. Domyślnie jest to `;`; dostępny jest też `,`. Wybierz ten, którego faktycznie używa Twój plik, w przeciwnym razie nagłówek nie zostanie rozpoznany.
5. Opcjonalnie wybierz **Podorganizacja** (wyświetlane tylko wtedy, gdy Twoja organizacja ma podorganizacje), aby przypisać do niej importowane wpisy.
6. W przypadku starego pliku jednojęzycznego z kolumną `label` ustaw **Język kolumny label**. Domyślnie jest to angielski; nie jest to potrzebne dla plików z jedną kolumną na język.
7. Wybierz **Importuj CSV**. Przycisk pozostaje nieaktywny, dopóki nie zostanie wybrany plik. **Zamknąć** zamyka okno bez importu.

**Format pliku**

- Pierwszy wiersz nazywa kolumny. Nazwy nie rozróżniają wielkości liter, a kolejność kolumn nie ma znaczenia.
- `value` jest wymagane. Dodaj co najmniej jedną kolumnę języka, używając kodów języków `en-us`, `de`, `fr`, `es-es`, `it`, `nl` lub `zh`. Kolumna `synonyms` jest opcjonalna.
- Zapisywane są tylko wypełnione komórki. Pusta komórka lub kolumna języka, której brakuje w pliku, pozostawia istniejącą etykietę w tym języku bez zmian, więc plik jednojęzyczny nigdy nie usuwa etykiet w innych językach.
- Wpisy, które już istnieją na liście, są aktualizowane zamiast duplikowane; ta sama wartość nie może występować w pliku dwa razy.
- Wartość może mieć co najwyżej 100 znaków, a etykieta co najwyżej 255 znaków.

Po imporcie okno informuje, ile wartości i etykiet zostało utworzonych i zaktualizowanych. Jeśli plik zostanie odrzucony, okno wyświetla listę dotkniętych wierszy wraz z przyczyną, na przykład brakującą kolumną `value`, nieobsługiwaną kolumną języka lub zduplikowaną wartością, a nic z pliku nie zostaje zapisane. Popraw wiersze i zaimportuj ponownie.

## Dodawanie tłumaczeń do wartości

W formularzu wpisu wybierz **Język** i wpisz jego **Etykieta**. Dostępne języki to angielski, niemiecki, francuski, hiszpański, włoski, niderlandzki i chiński. Wybierz **Dodaj tłumaczenie**, aby dodać kolejny język i etykietę. Przed zapisaniem uzupełnij lub usuń dodatkowe puste wiersze tłumaczeń. Gdy widoczny jest wiersz tłumaczenia, który można usunąć, jego ikona kosza usuwa to tłumaczenie z formularza; zapisz formularz, aby zachować zmianę.

## Listy i wiersze zdefiniowane przez system

Listy systemowe są oznaczone ikoną folderu z gwiazdką i nie można ich usuwać. Mogą zawierać dodatkowe wpisy utworzone przez Twoją organizację.

Wpisy zdefiniowane przez system i odziedziczone tłumaczenia mają pola chronione. Używaj edytowalnych kontrolek dla wpisów i tłumaczeń własnej organizacji. Brak akcji usuwania wskazuje wpis chroniony; lista systemowa może zawierać zarówno wpisy chronione, jak i utworzone przez organizację.

## Samouczek wideo: Dane podstawowe i listy wartości

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/pl.mp4" %}
Źródła danych podstawowych, listy wartości i ustawienia danych podstawowych w DocBits
{% endembed %}

Film pokazuje źródła danych podstawowych, listy wartości oraz ustawienia danych podstawowych typu dokumentu.
