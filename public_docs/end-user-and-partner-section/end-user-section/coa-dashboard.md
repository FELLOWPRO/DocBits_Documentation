# Certyfikaty analizy na pulpicie COA

Chcesz sprawdzić wyniki podane w konkretnym certyfikacie analizy (COA)? Pulpit COA wyświetla certyfikaty Twojej organizacji, do których masz dostęp. Dokument znajdziesz po jego identyfikatorze.

## Sprawdź dostęp

W organizacji musi być włączona opcja `COA_DASHBOARD`. Jeśli w menu brakuje tej pozycji lub zamiast listy widzisz komunikat, poproś administratora o sprawdzenie ustawienia i Twoich uprawnień. W razie potrzeby skontaktuj się ze [wsparciem technicznym](technical-support-in-docbits/README.md).

<figure><img src="../../.gitbook/assets/diagnostic-coa-pl-20261231.png" alt="Komunikat o braku dostępu do pulpitu COA"><figcaption><p>Jeśli dostęp jest zablokowany, użyj przycisku po lewej stronie, aby wrócić do głównego pulpitu.</p></figcaption></figure>

## Znajdź certyfikat

1. Wpisz identyfikator dokumentu. Lista zmienia się w trakcie wpisywania. Każde nowe wyszukiwanie zaczyna się od pierwszej strony.
2. Aby filtrować według statusu, wybierz ikonę suwaków obok pola wyszukiwania. Aby ponownie zobaczyć wszystkie certyfikaty, wyczyść filtry w tym samym menu lub wybierz łączną liczbę dokumentów nad listą.
3. Przycisk odświeżania obok ustawień kolumn wczytuje listę ponownie z aktywnymi filtrami. Pod tabelą możesz przechodzić między stronami i ustawić liczbę dokumentów na stronie na 10, 20, 25 lub 50.

## Odczytaj dane w kolumnach

Tabela zawiera **fikcyjne dane**. Nazwy pól pomogą Ci rozpoznać odpowiednie kolumny.

| Pole | Znaczenie | Przykład |
| --- | --- | --- |
| `Document_id` | Unikatowy identyfikator certyfikatu | COA-001 |
| `Status` | Etap przetwarzania oznaczony kolorową etykietą | W trakcie weryfikacji |
| `Filename` | Nazwa przesłanego pliku | Probka-001.pdf |
| `Created_on` | Data i godzina utworzenia | 12.10.2026, 09:30 |
| `Sub_org_name` | Jednostka organizacyjna, do której należy certyfikat | Laboratorium Północ |

Użyj strzałek w nagłówkach, aby posortować listę. Przeciągnij kolumny, aby zmienić ich kolejność. DocBits zapamięta układ na Twoim koncie. Ikona kolumn obok wyszukiwania pozwala [wyświetlać i ukrywać kolumny](dashboard/change-document-columns.md).

## Sprawdź dokument

Wybierz wiersz certyfikatu. Na [ekranie walidacji](validation-screen/README.md) pod adresem `/certificate-of-analysis/:id` możesz sprawdzić odczytane wartości, przypisać kody kreskowe do pól i zapisać lub wyeksportować dokument.

Zobacz też [opis pulpitu](dashboard/README.md) oraz instrukcję [filtrowania dokumentów](dashboard/filtering-documents.md).
