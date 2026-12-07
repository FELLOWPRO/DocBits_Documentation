---
description: INVOICENOW elektronische Dokumentenunterstützung in DocBits
---

# 🇸🇬 INVOICENOW

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Prüfen Sie die Profilkennungen für Singapur. Ein nationales Profil und das generische Peppol BIS können dieselbe UBL-Syntax nutzen, ohne alle Geschäftsregeln zu teilen. Länderübersicht: [Singapur](singapore.md).
{% endhint %}

| Eigenschaft          | Wert                 |
| -------------------- | -------------------- |
| **Land / Region**    | Singapur             |
| **Dokumenttypen**    | Rechnung, Gutschrift |
| **Format**           | UBL 2.1 XML (Peppol) |
| **Standard**         | InvoiceNow (IMDA)    |

InvoiceNow ist Singapurs nationale E-Invoicing-Initiative auf Basis des Peppol-Netzwerks, geleitet von der IMDA (Infocomm Media Development Authority). Sie ermöglicht Unternehmen den Austausch strukturierter elektronischer Rechnungen im UBL-2.1-Format über Peppol Access Points.

## InvoiceNow SG

DocBits hat außerdem einen Eintrag **InvoiceNow SG**. Er ist die Singapur-spezifische Lokalisierung des Standards Peppol BIS Billing: Er erweitert das Peppol-Basismodell um Geschäftsregeln für Singapur, die GST-Behandlung und Anforderungen an die UEN-Kennung (Unique Entity Number). Beide Einträge verwenden UBL-2.1-XML, dieselbe Vorschau und dieselben Komponenten und sind deshalb auf dieser Seite beschrieben. Prüfen Sie die Profilkennungen für Singapur in Ihrer Datei, um zu erkennen, welcher Eintrag zutrifft.

## Wo Sie es finden

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie den Dokumenttyp aus und öffnen Sie **E-Doc**. Dort sehen Sie die drei Schritte, die DocBits für dieses Format ausführt (Transformation, Extraction Paths, Preview). Siehe [Elektronische Dokumente und EDI-Konfiguration](../README.md).

## Was DocBits bietet

| Komponente       | Status         |
| ---------------- | -------------- |
| Vorschau         | ✅ Unterstützt |
| Feldextraktion   | ✅ Unterstützt |
| Transformation   | ✅ Unterstützt |

Dies sind die Schritte, die DocBits für dieses Format bereitstellt. Sie bestätigen weder eine digitale Signatur noch die Annahme durch eine Steuerbehörde oder ein Netzwerk. Testen Sie vor dem Produktivstart repräsentative Dateien Ihrer eigenen Handelspartner.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/invoicenow-preview.png" alt="InvoiceNow-Rechnungsvorschau in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine singapurische InvoiceNow-Rechnung</p></figcaption></figure>

## Verwandte Seiten

* [Singapur](singapore.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
* [Unterstützte elektronische Dokumente](./)
