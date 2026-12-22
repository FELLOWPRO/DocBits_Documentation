# Dodawanie nowej kolumny

Dodaj kolumnę, gdy dla każdej pozycji trzeba zapisać wartość, której nie obejmują kolumny domyślne, na przykład centrum kosztów, numer projektu lub wewnętrzny numer artykułu.

## Zanim zaczniesz

* Zdecyduj, do której **tabeli** należy kolumna. Większość typów dokumentów ma jedną tabelę (na przykład `INVOICE_TABLE`). Jeśli lista jest pusta, najpierw kliknij **Create new table**; okno prosi tylko o nazwę tabeli.
* Zdecyduj o **typie**: **Amount** dla kwot pieniężnych, **Number** dla ilości, **Date**, **BOOLEAN** dla tak/nie, **STRING** dla wszystkiego innego. Lista rozwijana pokazuje dokładnie te etykiety. Po zapisaniu nie można zmienić typu.
* Sprawdź, czy **kolumna domyślna** o tym samym znaczeniu już istnieje, ale jest ukryta. Ukryte kolumny są wyświetlane z ustawioną flagą *Hidden*; więc odkryj ją zamiast tworzyć duplikat.

## Kroki

1. Otwórz **Settings → Document Processing → Document Types**, a następnie kliknij łącze **Tables** w stopce karty typu dokumentu. Strona nosi tytuł *Table columns* i jest dostępna tylko dla administratorów.
2. Kliknij **Dodaj nową kolumnę tabeli** (w tekście: Add new table column).

<figure><img src="../../../../../.gitbook/assets/table-columns-add-dialog-20261207-pl.png" alt="Okno Dodaj nową kolumnę tabeli z polami Tytuł, Czy kolumna jest wymagana, Wybierz typ kolumny i Wybierz tabelę oraz przyciskami Anulować i Przystępować"><figcaption><p>Dodaj nową kolumnę tabeli</p></figcaption></figure>

3. Wypełnij okno:

| Pole | Co wpisać |
|---|---|
| **Tytuł** (Title) | Etykieta widoczna dla użytkownika na ekranie walidacji, na przykład `Cost Centre`. Używaj wyłącznie liter i cyfr (podpowiedź w oknie brzmi *Only use Words and numbers*). Spacje zamieniane są na podkreślenia; umlauty i myślniki są odrzucane. DocBits tworzy z niej techniczną *Column name* wielkimi literami (`COST_CENTRE`). |
| **Czy kolumna jest wymagana?** (Is column required?) | Zaznacz, gdy dokumentu nie wolno zatwierdzić, dopóki kolumna jest pusta w którymkolwiek wierszu. |
| **Wybierz typ kolumny** (Select column type) | Zobacz listę typów powyżej. |
| **Wybierz tabelę** (Select Table) | Tabela, która otrzyma kolumnę. Wstępnie wybrana, gdy typ dokumentu ma jedną lub dwie tabele. |

4. Kliknij **Przystępować**. Okno potwierdzenia przypomina, że nowa kolumna dotyczy **wszystkich przyszłych faktur każdego dostawcy**, a nie tylko otwartego dokumentu.

<figure><img src="../../../../../.gitbook/assets/mef178-column-create-confirm-pl.png" alt="Okno potwierdzenia „Utworzyć nową kolumnę tabeli?” z przyciskami Anulować i Utwórz kolumnę"><figcaption><p>Potwierdź, zanim kolumna zostanie utworzona dla wszystkich dostawców.</p></figcaption></figure>

5. Po utworzeniu sprawdź ustawienia na liście. Tylko do odczytu i Ukryta są początkowo wyłączone. Use AI zaczyna od Domyślne; własna kolumna zwykle nie jest wtedy żądana. Wybierz Tak, jeśli ekstrakcja strukturalna ma jej żądać.

## Po dodaniu

* Kolumna jest **pusta w istniejących dokumentach**. Jest wypełniana w dokumentach przesłanych lub zrestartowanych po zmianie.
* Dla dostawców z **wytrenowanymi regułami** otwórz jeden z ich dokumentów w trenowaniu tabel i zmapuj nową kolumnę, w przeciwnym razie kolumna pozostanie dla tego dostawcy pusta. Zobacz [Defining tables and columns](../../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).
* Dla strukturalnej ekstrakcji AI ustaw Use AI własnej kolumny na Tak i sprawdź podgląd. Samo utworzenie kolumny nie wystarcza. Sprawdź mapowania i instrukcje dostawcy, ponownie przetwórz dokument testowy i zweryfikuj wynik.
* Dodaj kolumnę do **mapowania eksportu**, jeśli system ERP ma ją otrzymywać, zobacz [Export](../../../document-processing/export/README.md).

## Komunikaty

| Komunikat | Znaczenie |
|---|---|
| *Column name already exists* | Kolumna o tej nazwie technicznej już istnieje w tabeli, możliwe że jako ukryta kolumna domyślna. Wybierz inny tytuł albo odznacz *Hidden* przy istniejącej kolumnie. |
| *Another column with this name already exists.* | Serwer znalazł przy zapisie kolumnę o tej nazwie. Wybierz inny tytuł. |
| *Column name already exists – Please activate it in Table Column settings* | Ogólny komunikat wyświetlany, gdy utworzenie kolumny się nie powiedzie. Jeśli nazwa nie jest zajęta, sprawdź tytuł i typ i spróbuj ponownie; jeśli błąd się powtarza, skontaktuj się z pomocą techniczną. |
| *No table exists. Please create table before creating columns.* | Typ dokumentu nie ma jeszcze tabeli: najpierw kliknij **Create new table**. |

Informacje o tym, jak AI używa kolumn, znajdziesz w [Structured Output dla tabel](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
