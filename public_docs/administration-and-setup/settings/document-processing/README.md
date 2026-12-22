# Przetwarzanie dokumentów

Ustawienia w sekcji **Document Processing** określają, jak DocBits odczytuje, klasyfikuje, wzbogaca, waliduje i eksportuje dokumenty oraz jak długo je przechowuje. Znajdziesz je w **Settings** w grupie **Document Processing**.

Większość obszarów zmienia zachowanie dla **każdego nowego dokumentu** organizacji. Najpierw sprawdź zmianę na dokumencie testowym i zmieniaj jeden obszar naraz, aby wiedzieć, która zmiana jaki miała skutek.

| Obszar | Do czego służy | Kiedy go zmienić |
| --- | --- | --- |
| [Document Types](../global-settings/document-types/README.md) | Pola, tabele i opcje dla każdego typu dokumentu. | Gdy typ dokumentu potrzebuje innych pól lub zachowania. |
| [Import](import/README.md) | Automatyczny import przez FTP/SFTP i e-mail. | Gdy dokumenty mają trafiać automatycznie. |
| [OCR Settings](ocr-settings.md) | Sposób odczytywania tekstu z dokumentów. | Gdy brakuje tekstu lub jest odczytany błędnie. |
| [Classification And Extraction](classification-and-extraction/README.md) | Sposób rozpoznawania typu dokumentu i wyodrębniania wartości. | Gdy dokumenty są przypisywane do złego typu lub brakuje wartości. |
| [Lookup Master Data](master-data-lookup.md) | Porównuje wyodrębnione wartości z danymi podstawowymi. | Gdy wartości mają być uzupełniane lub sprawdzane względem danych referencyjnych. |
| [List Of Values](list-of-values.md) | Listy dozwolonych wartości pól. | Gdy pole ma przyjmować tylko zdefiniowane wartości. |
| [Rule Manager](rule-manager/README.md) | Reguły rozwiązywania różnic między danymi faktury i zamówienia. | Gdy dopasowanie PO lub eksport wymaga własnych reguł rozwiązywania. |
| [Decision Trees](decision-trees/README.md) | Routing i decyzje oparte na regułach. | Gdy dokumenty mają być kierowane lub wyceniane według warunków. |
| [E-Documents](e-documents/README.md) | Walidacja faktur elektronicznych (na przykład XRechnung, ZUGFeRD). | Gdy przychodzące faktury elektroniczne mają być sprawdzane względem standardów. |
| [Due Date Calculation](due-date-calculation.md) | Jak terminy płatności i terminy rabatów wynikają z warunków płatności. | Gdy terminy płatności odbiegają od Twoich warunków płatności. |
| [Export](export/README.md) | Gdzie i jak eksportowane są przetworzone dokumenty. | Gdy dokumenty mają opuszczać DocBits w inny sposób. |
| [Module](module/README.md) | Przełączniki modułów opcjonalnych, na przykład zamówień i finansów. | Gdy moduł ma zostać włączony lub wyłączony. |
| [Documents Expiry](documents-expiry.md) | Jak długo dokumenty są przechowywane, zanim zostaną usunięte. | Gdy zmieniają się zasady retencji. |

## Od czego zacząć, gdy coś jest nie tak

| Co chcesz sprawdzić | Przewodnik |
| --- | --- |
| Brakuje tekstu lub jest odczytany błędnie | [OCR Settings](ocr-settings.md) |
| Wartość ma być porównana z danymi referencyjnymi | [Lookup Master Data](master-data-lookup.md) lub [List Of Values](list-of-values.md) |
| Termin płatności jest nieoczekiwany | [Due Date Calculation](due-date-calculation.md) |
| Dokument ma opuścić DocBits | [Export](export/README.md) |
| Reguła ma kierować lub zmieniać dokument | [Decision Trees](decision-trees/README.md) |
