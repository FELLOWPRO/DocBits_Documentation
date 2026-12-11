# XRechnung Überblick

Wie DocBits die Rechnung prüft und wann ein Fehler die Verarbeitung stoppt, lesen Sie unter [E-Rechnungs-Prüfung mit KoSIT-Regeln](../../../../document-processing/e-documents/validation-rules/README.md).

## Einführung

XRechnung ist ein deutscher Standard für die elektronische Rechnungsstellung in der öffentlichen Verwaltung. Er basiert auf der europäischen Norm EN 16931 und existiert in zwei technischen Syntaxen: **UBL** (Universal Business Language) und **CII** (Cross Industry Invoice). DocBits liest XRechnung-Rechnungen, extrahiert ihre strukturierten Daten in DocBits-Felder und kann das Ergebnis in Infor-Systeme exportieren. Die genauen Versionen und Grenzen je Land stehen in den Länderanleitungen unten.

## XRechnung-Versionen in dieser Dokumentation

| Version | Syntax | Feldzuordnung | Beispielexport |
| :--- | :--- | :--- | :--- |
| 1.2 | CII | [CII-Feldzuordnung](xrechnung-3-0.md) | [UBL-Beispiel](../e-invoice-examples/xrechnung-1.2.md) |
| 2.0 | UBL | nicht separat dokumentiert | [Beispiel](../e-invoice-examples/xrechnung-2.0.md) |
| 2.1 | CII | [CII-Feldzuordnung](xrechnung-3-0.md) | [Beispiele](../e-invoice-examples/README.md) |
| 2.2, 2.3 | UBL | nicht separat dokumentiert | [Beispiele](../e-invoice-examples/README.md) |
| 3.0, 3.0.1, 3.0.2 | CII | [CII-Feldzuordnung](xrechnung-3-0.md) | [Beispiele](../e-invoice-examples/README.md) |

Die Seite zur Feldzuordnung behandelt die CII-Syntax für die Versionen 1.2, 2.1, 3.0, 3.0.1 und 3.0.2. Die Beispieldateien auf der Seite [E-Rechnungsbeispiele](../e-invoice-examples/README.md) sind UBL (plus ein Cross-Industry-Invoice-Beispiel).

## Datenfluss

1. **Extraktion**: DocBits liest das XML entsprechend der XRechnung-Version und der Syntax (CII oder UBL).
2. **Feldzuordnung**: Die extrahierten Werte werden den Standardfeldern von DocBits zugeordnet.
3. **ERP-Zuordnung**: Die DocBits-Felder werden den Feldern der Infor-Lieferantenrechnungsnachricht zugeordnet (dem `SyncSupplierInvoice`-BOD, einem von Infor definierten XML-Geschäftsdokument).
4. **Export**: Die zugeordneten Daten werden in das Infor-System exportiert.

## Standards hinter der Zuordnung

* **UN/CEFACT CII**: Grundlage der XML-Struktur von XRechnung CII.
* **OAGIS**: der Standard, auf dem die Infor-BODs basieren.
* **EN 16931**: die europäische Norm für elektronische Rechnungen.

## Verwandte Seiten

* [XRechnung konfigurieren](configuration.md): die Dateien, die ein Administrator pflegt.
* [Standard-Vorschau](standard-preview.md): die lesbare Darstellung einer XRechnung.
* [E-Rechnungsbeispiele](../e-invoice-examples/README.md).
* [eDocs-Formate, Versionen und Länderanleitungen](../supported-electronic-documents/README.md).
