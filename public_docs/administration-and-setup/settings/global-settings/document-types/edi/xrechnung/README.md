# Przegląd XRechnung

[Sprawdzanie e-faktur według reguł KoSIT](../../../../document-processing/e-documents/validation-rules/README.md)

## Wprowadzenie

XRechnung to niemiecki standard fakturowania elektronicznego dla administracji publicznej. Opiera się na europejskiej normie EN 16931 i występuje w dwóch składniach technicznych: **UBL** (Universal Business Language) i **CII** (Cross Industry Invoice). DocBits odczytuje faktury XRechnung, wyodrębnia ich ustrukturyzowane dane do pól DocBits i może wyeksportować wynik do systemów Infor. Dokładne wersje i ograniczenia dla poszczególnych krajów podano w przewodnikach krajowych poniżej.

## Wersje XRechnung w tej dokumentacji

| Wersja | Składnia | Mapowanie pól | Przykładowy eksport |
| :--- | :--- | :--- | :--- |
| 1.2 | CII | [Mapowanie pól CII](versions/xrechnung-3-0.md) | [Przykład UBL](../e-invoice-examples/xrechnung-1.2.md) |
| 2.0 | UBL | nie jest opisane osobno | [Przykład](../e-invoice-examples/xrechnung-2.0.md) |
| 2.1 | CII | [Mapowanie pól CII](versions/xrechnung-3-0.md) | [Przykłady](../e-invoice-examples/README.md) |
| 2.2, 2.3 | UBL | nie jest opisane osobno | [Przykłady](../e-invoice-examples/README.md) |
| 3.0, 3.0.1, 3.0.2 | CII | [Mapowanie pól CII](versions/xrechnung-3-0.md) | [Przykłady](../e-invoice-examples/README.md) |

Strona z mapowaniem pól obejmuje składnię CII dla wersji 1.2, 2.1, 3.0, 3.0.1 i 3.0.2. Pliki przykładowe na stronie [Przykłady e-faktur](../e-invoice-examples/README.md) są w formacie UBL (plus jeden przykład Cross Industry Invoice).

## Przepływ danych

1. **Wyodrębnianie**: DocBits analizuje XML zgodnie z wersją i składnią XRechnung (CII lub UBL).
2. **Mapowanie pól**: Wyodrębnione wartości są mapowane na standardowe pola DocBits.
3. **Dopasowanie do ERP**: Pola DocBits są mapowane na pola komunikatu faktury dostawcy Infor (`SyncSupplierInvoice` BOD, dokument biznesowy XML zdefiniowany przez Infor).
4. **Eksport**: Zmapowane dane są eksportowane do systemu Infor.

## Standardy stojące za mapowaniem

* **UN/CEFACT CII**: podstawa struktury XML XRechnung CII.
* **OAGIS**: standard, na którym opierają się BOD Infor.
* **EN 16931**: europejski standard e-fakturowania.

## Powiązane strony

* [Konfiguracja XRechnung](configuration.md): pliki, którymi zarządza administrator.
* [Podgląd standardowy](standard-preview.md): czytelny widok XRechnung.
* [Przykłady e-faktur](../e-invoice-examples/README.md).
* [Formaty eDocs, wersje i przewodniki krajowe](../supported-electronic-documents/README.md).
