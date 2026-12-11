# XRechnung-overzicht

[E-facturen controleren met de regels van KoSIT](../../../../document-processing/e-documents/validation-rules/README.md)

## Inleiding

XRechnung is een Duitse e-factureringsstandaard voor het openbaar bestuur. De standaard is gebaseerd op de Europese norm EN 16931 en bestaat in twee technische syntaxissen: **UBL** (Universal Business Language) en **CII** (Cross Industry Invoice). DocBits leest XRechnung-facturen, haalt de gestructureerde gegevens eruit naar DocBits-velden en kan het resultaat exporteren naar Infor-systemen. De exacte versies en beperkingen per land staan in de landengidsen hieronder.

## XRechnung-versies in deze documentatie

| Versie | Syntaxis | Veldmapping | Voorbeeldexport |
| :--- | :--- | :--- | :--- |
| 1.2 | CII | [CII-veldmapping](xrechnung-3-0.md) | [UBL-voorbeeld](../e-invoice-examples/xrechnung-1.2.md) |
| 2.0 | UBL | niet apart gedocumenteerd | [Voorbeeld](../e-invoice-examples/xrechnung-2.0.md) |
| 2.1 | CII | [CII-veldmapping](xrechnung-3-0.md) | [Voorbeelden](../e-invoice-examples/README.md) |
| 2.2, 2.3 | UBL | niet apart gedocumenteerd | [Voorbeelden](../e-invoice-examples/README.md) |
| 3.0, 3.0.1, 3.0.2 | CII | [CII-veldmapping](xrechnung-3-0.md) | [Voorbeelden](../e-invoice-examples/README.md) |

De pagina met de veldmapping behandelt de CII-syntaxis voor de versies 1.2, 2.1, 3.0, 3.0.1 en 3.0.2. De voorbeeldbestanden op de pagina [Voorbeelden van e-facturen](../e-invoice-examples/README.md) zijn UBL (plus één Cross Industry Invoice-voorbeeld).

## Gegevensstroom

1. **Extractie**: DocBits parseert de XML volgens de XRechnung-versie en -syntaxis (CII of UBL).
2. **Veldmapping**: de geëxtraheerde waarden worden toegewezen aan standaard DocBits-velden.
3. **Afstemming op het ERP**: DocBits-velden worden toegewezen aan de velden van het Infor-bericht voor inkoopfacturen (de `SyncSupplierInvoice` BOD, een door Infor gedefinieerd XML-bedrijfsdocument).
4. **Exporteren**: de toegewezen gegevens worden geëxporteerd naar het Infor-systeem.

## Standaarden achter de mapping

* **UN/CEFACT CII**: de basis van de XRechnung CII-XML-structuur.
* **OAGIS**: de standaard waarop Infor BOD's zijn gebaseerd.
* **EN 16931**: de Europese standaard voor e-facturering.

## Gerelateerde pagina's

* [XRechnung configureren](configuration.md): de bestanden die een beheerder onderhoudt.
* [Standaardvoorbeeld](standard-preview.md): de leesbare weergave van een XRechnung.
* [Voorbeelden van e-facturen](../e-invoice-examples/README.md).
* [eDocs-formaten, versies en landengidsen](../supported-electronic-documents/README.md).
