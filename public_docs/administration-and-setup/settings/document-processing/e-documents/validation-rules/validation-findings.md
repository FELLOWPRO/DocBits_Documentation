# Kody w raporcie walidacyjnym

Znajdź kod w raporcie i otwórz wskazany wiersz XML. Zacznij od błędów odczytu, bo mogą uniemożliwić dalszą kontrolę.

[Raport walidacyjny](validation-report.md)

## Plik i załącznik XML

| Kod | Co zrobić |
| --- | --- |
| `PDF-UNREADABLE` | Otwórz oryginalny PDF. Jeśli jest uszkodzony, poproś o nową kopię. |
| `PDFA-NOT-A3` | Sprawdź wersję PDF/A. W razie potrzeby poproś o eksport do PDF/A-3. |
| `FX-AF-MISSING` | Poproś dostawcę o ponowne utworzenie PDF z osadzonym plikiem XML faktury. |
| `XML-PARSE` | Sprawdź wskazany wiersz i kolumnę. Poproś o poprawienie błędnego znacznika XML. |
| `XSD-VALIDATION-ERROR` | Struktura nie odpowiada schematowi. Przekaż dostawcy nazwę elementu i ścieżkę XML. |

## Wersja i zakres kontroli

| Kod | Co zrobić |
| --- | --- |
| `VAL-VERSION-NOT-ALLOWED` | Porównaj podaną wersję z wersjami akceptowanymi dla tego typu dokumentu. |
| `VAL-PROFILE-NOT-ALLOWED` | Sprawdź z administratorem profil ZUGFeRD lub Factur-X. |
| `VAL-VERSION-NO-BUNDLE` | Brakuje reguł dla tej wersji. DocBits nie sprawdził schematu ani reguł biznesowych. Może się tak zdarzyć przy XRechnung 4.0 Preview. |
| `VAL-FORMAT-UNSUPPORTED` | Brak reguł dla tego formatu. Sam ten komunikat nie blokuje faktury. Skontaktuj się z administratorem. |
| `VAL-RULES-NOT-CHECKED` | Nie zastosowano reguł biznesowych. Podaj administratorowi format, profil i czas kontroli. |

## Identyfikatory i kwoty

| Kod | Co zrobić |
| --- | --- |
| `BR-CO-26` | Poproś o co najmniej jeden identyfikator sprzedawcy w XML (BT-29, BT-30 lub BT-31). |
| `BR-DE-15` | Brakuje numeru referencyjnego nabywcy (BT-10). Przekaż dostawcy uzgodnioną wartość. |
| `VAL-BUYER-REFERENCE-MISSING` | Organizacja wymaga numeru referencyjnego w tym formacie. Sprawdź ustawienia kreatora. |
| `VAL-AMOUNT-SUM-MISMATCH` | Porównaj kwotę z obliczoną sumą i sprawdź tolerancję zaokrągleń. |

## Dane bankowe i VAT

| Kod | Co zrobić |
| --- | --- |
| `VAL-IBAN-CHECKSUM` | Suma kontrolna jest błędna. Poproś dostawcę o sprawdzenie numeru IBAN. |
| `VAL-IBAN-COUNTRY-NOT-ALLOWED` | Porównaj prefiks IBAN z dozwolonym krajem. |
| `VAL-BIC-MISSING` | Brakuje kodu BIC wymaganego do przelewu. Sprawdź metodę płatności. |
| `VAL-BIC-INVALID` | Poproś dostawcę o sprawdzenie formatu kodu BIC. |
| `VAL-VAT-REVERSE-CHARGE-NOT-ACCEPTED` | Sprawdź, czy akceptujesz odwrotne obciążenie (`AE`). |
| `VAL-VAT-INTRA-COMMUNITY-NOT-ACCEPTED` | Sprawdź ustawienie dotyczące dostaw wewnątrzwspólnotowych (`K`). |

Po zmianie ustawień uruchom przetwarzanie ponownie. Jeśli dostawca poprawił fakturę, przetwórz nowy plik jako osobny dokument.

[Następny krok i odrzucenie dokumentu](validation-next-step-and-reject.md)
