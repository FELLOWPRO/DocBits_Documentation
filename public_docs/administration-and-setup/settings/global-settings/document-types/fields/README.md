# Pola

Strona **Ustawienia pola** typu dokumentu wymienia każde pole, które DocBits wyodrębnia lub zapisuje dla tego typu. Tutaj decydujesz, które pola są potrzebne do walidacji i jak pewne musi być rozpoznanie każdego z nich. Otwórz stronę z karty typu dokumentu: **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**, a następnie **Pola** na karcie.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-pl.png" alt="Strona Ustawienia pola typu dokumentu Faktura: suwaki OCR i WYNIK DOPASOWANIA oraz przycisk Przywróć ustawienia domyślne u góry, poniżej grupa Szczegóły faktury z jednym wierszem na pole i kolumnami Wymagany, Tylko do odczytu, Ukryty, Wymuszenie walidacji, Liczy się jako korekta, Użyj sztucznej inteligencji, OCR, Wynik dopasowania i Formuła"><figcaption><p>Strona <strong>Ustawienia pola</strong> typu dokumentu Faktura. Przełączniki i progi w wierszu dotyczą tylko tego jednego pola.</p></figcaption></figure>

## Przegląd

Każde pole można dostosować, aby zoptymalizować dokładność i wydajność przechwytywania oraz walidacji danych. Zmiana na tej stronie dotyczy tylko danego typu dokumentu; inne typy dokumentów zachowują własne ustawienia pól. Kiedy i dlaczego warto zmieniać ustawienia pól, opisuje [Cel i zastosowanie](purpose-and-use.md).

## Co kontroluje ta strona

* **Ustawienia rozpoznawania**: suwaki **OCR** i **WYNIK DOPASOWANIA** u góry zapisują swoją wartość w komórkach **OCR** i **WYNIK DOPASOWANIA** **wszystkich** wierszy pól typu dokumentu naraz (suwaki pokazują najwyższą wartość znalezioną w wierszach). Następnie możesz zmienić wartość pojedynczych pól w ich własnym wierszu.
* **Przywróć ustawienia domyślne** (czerwony przycisk): resetuje **wszystkie** ustawienia pól tego typu dokumentu, nie tylko suwaki: Wymagany, Tylko do czytania, Ukryty, Wymuszenie walidacji, progi, zmienione nazwy wyświetlane, Użyj sztucznej inteligencji oraz Liczy się jako korekta. Pola i grupy utworzone przez Ciebie są zachowywane. Działa natychmiast, bez potwierdzenia i bez **Zapisz ustawienia**, więc używaj go tylko wtedy, gdy zamierzasz odrzucić wszystkie zmiany typu dokumentu.
* **Grupy pól**: pola są pogrupowane według obszaru dokumentu, na przykład *Szczegóły faktury*, *Szczegóły płatności* i *Zamówienie zakupu*. **Utwórz pole** w nagłówku grupy dodaje pole do tej grupy. **Utwórz nową grupę** prosi o **Nazwę** (bez spacji) i **Tytuł** i od razu tworzy grupę. Grupę utworzoną przez Ciebie można usunąć ikoną kosza w jej nagłówku; grupy domyślne są zablokowane.
* **Szukaj według nazwy**: filtruje listę podczas pisania; dopasowuje nazwę wyświetlaną, nazwę techniczną i tytuł grupy.
* **Zapisz ustawienia**: zapisuje zmiany wprowadzone w wierszach pól (przełączniki, progi, nazwy wyświetlane). Utworzenie pola lub grupy jest zapisywane natychmiast i nie wymaga tego przycisku; **Przywróć ustawienia domyślne** również działa natychmiast.
* **Ustawienia danych głównych**: otwiera dane główne wyszukiwania typu dokumentu.

## Kolumny wiersza pola

* **Pola**: pole wejściowe z nazwą widoczną dla użytkowników (nazwa wyświetlana), z nazwą techniczną pola drobnym drukiem. Nazwę wyświetlaną możesz edytować bezpośrednio w wierszu i zapisać przyciskiem **Zapisz ustawienia**. Nazwy technicznej i typu danych nie można zmienić.
* **WYMAGANY**: dokument nie może zakończyć walidacji, dopóki pole jest puste.
* **TYLKO DO CZYTANIA**: wartość jest wyświetlana, ale nie można jej edytować podczas walidacji.
* **UKRYTY**: pole nie jest wyświetlane w interfejsie. Włączenie tej opcji wyłącza też **Wymagany** i **Wymuszenie walidacji** dla wiersza i blokuje oba pola wyboru.
* **WYMUSZENIE WALIDACJI**: wartość musi przejść reguły walidacji pola, zanim dokument będzie mógł zostać zwalidowany.
* **LICZY SIĘ JAKO KOREKTA**: po wyłączeniu zmiana wartości tego pola nie jest liczona jako ręczna korekta we wskaźniku touchless. Dla zwykłych pól pozostaw włączone.
* **Użyj sztucznej inteligencji**: czy ekstrakcja AI wypełnia pole. **Domyślne** zachowuje wbudowane zachowanie pola, **Tak** i **Nie** wymuszają zachowanie dla tego pola. Końcówka każdej opcji (**żądane** / **nie zażądano**) mówi, co ekstrakcja aktualnie robi z polem.
* **OCR** i **WYNIK DOPASOWANIA**: progi dla tego jednego pola. Wiersze zawsze mają wartość (50, o ile nie zmieniono); nie ma zachowania „puste oznacza użycie suwaka”.
* Ikony na końcu wiersza: ikona kosza usuwa utworzone przez Ciebie pole (pola domyślne są zablokowane; potwierdzasz pytanie o pewność), kolejna ikona otwiera **Zaktualizuj klucz tłumaczenia** dla etykiety pola, a ikona informacji pokazuje podpowiedź.

Pole wyboru w nagłówku kolumn **WYMAGANY**, **TYLKO DO CZYTANIA**, **UKRYTY** i **WYMUSZENIE WALIDACJI** włącza lub wyłącza daną kolumnę dla wszystkich pól typu dokumentu naraz. Jeśli kilku ustawień nie można zastosować, komunikat prosi o przejrzenie wierszy.

## Edycja pola

Dla istniejącego pola nie ma okna edycji. Zmień nazwę wyświetlaną w komórce **Pola** wiersza, zmień przełączniki i progi w tym samym wierszu i kliknij **Zapisz ustawienia**. Nazwy i typu danych istniejącego pola nie można zmienić; aby uzyskać inną nazwę lub typ, utwórz nowe pole.

Aby przenieść pola do innej grupy, zaznacz je w pierwszej kolumnie i wybierz **Przypisz ponownie grupę pól** z menu w nagłówku tabeli, a następnie wskaż grupę docelową.

<figure><img src="../../../../../.gitbook/assets/fields-use-ai-dropdown-20261207-pl.png" alt="Ustawienia pola z otwartą listą Użyj sztucznej inteligencji w wierszu Numer faktury, z opcjami Domyślne żądane, Tak poproszono i Nie nie poproszono"><figcaption><p>Lista <strong>Użyj sztucznej inteligencji</strong> w wierszu pola oferuje <strong>Domyślne</strong>, <strong>Tak</strong> i <strong>Nie</strong>.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-translation-key-20261207-pl.png" alt="Okno Zaktualizuj klucz tłumaczenia dla pola invoice_id z polami Nazwa pola, Tytuł i Klucz do tłumaczenia oraz przyciskami Z powrotem i Aktualizacja"><figcaption><p>Ikona tłumaczenia na końcu wiersza otwiera okno <strong>Zaktualizuj klucz tłumaczenia</strong>.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-reassign-group-20261207-pl.png" alt="Okno Reassign Fields Group z listą Select Group oraz przyciskami Z powrotem i Zapisz"><figcaption><p>Pozycja menu <strong>Przypisz ponownie grupę pól</strong> otwiera okno przenoszenia zaznaczonych pól do innej grupy (tytuł okna jest w interfejsie wyświetlany po angielsku: Reassign Fields Group).</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-group-20261207-pl.png" alt="Okno Szczegóły typu dokumentu dla nowej grupy pól z polami Nazwa i Tytuł oraz przyciskami Anulować i Zapisz"><figcaption><p><strong>Utwórz nową grupę</strong> prosi o nazwę bez spacji i o tytuł.</p></figcaption></figure>

## Typy dokumentów z podtypami

Po otwarciu dla podtypu strona pokazuje drugą kartę nazwaną od nadrzędnego typu dokumentu i kończącą się na **Fields (ReadOnly)**, która wymienia pola odziedziczone po nadrzędnym typie dokumentu jako odniesienie; zmienia się je w nadrzędnym typie dokumentu.

{% hint style="info" %}
Dodawanie pola, w tym pola przenoszącego opłatę, opisano krok po kroku w [Nowe pola z dodatkowymi opłatami](new-fields-with-charges.md). Samo okno dialogowe opisuje [Dodawanie i edytowanie pól](adding-and-editing-fields.md).
{% endhint %}

## Zalecenia

* Oznaczaj jako **Wymagany** tylko pola, których naprawdę potrzebujesz dalej, na przykład do eksportu. Każde wymagane pole blokuje walidację, dopóki jest puste.
* Używaj **Wymuszenia walidacji** tylko dla krytycznych wartości, takich jak kwoty. Każde wymuszone pole dodaje ręczną kontrolę dla każdego dokumentu.
* Pozostaw wartości OCR i WYNIK DOPASOWANIA na poziomie 50, dopóki nie zauważysz wzorca zbędnych lub pominiętych ostrzeżeń, a następnie zmień progi tylko w wierszach dotkniętych pól. Przesunięcie suwaka nadpisuje wartość każdego wiersza pola.
* Przetestuj każdą zmianę na kilku prawdziwych dokumentach danego typu, zanim na niej polegasz. W środowisku klienta wprowadź zmianę najpierw w organizacji testowej.
* Jeśli coś nie działa zgodnie z oczekiwaniami, zob. [Rozwiązywanie problemów](troubleshooting-2.md).
