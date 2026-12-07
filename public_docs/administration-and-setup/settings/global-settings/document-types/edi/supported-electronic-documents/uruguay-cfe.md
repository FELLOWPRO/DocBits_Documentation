---
description: Unterstützung für das elektronische Dokument URUGUAY CFE in DocBits
---

# 🇺🇾 URUGUAY CFE

Verwenden Sie diese Seite, wenn uruguayische Lieferanten elektronische Steuerdokumente (CFE) als XML senden. DocBits liest das XML und verwendet es für die Vorschau und die Rechnungsfelder. Diese Seite behandelt den generischen CFE-Eintrag, die Schemaversionen 24 und 25 sowie e-Factura.

{% hint style="info" %}
Bestätigen Sie die CFE-Schemaversion Ihrer Datei und verwenden Sie den passenden Eintrag. Das Einlesen einer Datei übermittelt nichts an die DGI, und eine erfolgreich gelesene Datei ist kein Nachweis, dass die DGI sie akzeptiert hat.
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Uruguay |
| **Dokumenttypen** | e-Rechnung, e-Ticket, Gutschrift, Belastungsanzeige |
| **Format** | XML |
| **Standard** | CFE (Comprobante Fiscal Electrónico) |

Der Dokumenttyp Gutschrift hat eine eigene Seite: [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md).

## Einträge und Versionen

| Genaue Formatbezeichnung | Bedeutung | Dokumenttypen |
| --- | --- | --- |
| `URUGUAY CFE` | Generischer Eintrag. CFE ist der uruguayische Standard für elektronische Steuerdokumente, der von der DGI (Dirección General Impositiva) reguliert wird. Er deckt e-Factura (Typ 111), e-Ticket (Typ 101) sowie deren Gutschrifts- und Belastungsvarianten ab. | e-Rechnung, e-Ticket, Gutschrift, Belastungsanzeige |
| `URUGUAY CFE 24` | Schemaversion 24. Wird von vielen bestehenden Dokumenten verwendet; enthält die von der DGI geforderten Felder, etwa den CAE (Código de Autorización Electrónico). | e-Rechnung, Gutschrift |
| `URUGUAY CFE 25` | Schemaversion 25 mit aktualisierten Validierungsregeln und Feldanforderungen für Dokumente, die bei der DGI eingereicht werden. | e-Rechnung, Gutschrift |
| `URUGUAY E-FACTURA` | Der Dokumenttyp elektronische Rechnung innerhalb von CFE (Typ 111), der für formelle B2B-Transaktionen zwischen RUT-registrierten Unternehmen verwendet wird. | e-Rechnung |

## So verarbeitet DocBits das Format

Für Rechnungen hat jeder Eintrag Klassifizierung, Transformation, Vorschau und Extraktionspfade. Die [Anleitung Uruguay](uruguay.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Gutschriften: Für `URUGUAY E-FACTURA` und `URUGUAY E-NOTA CREDITO` hat die Regelliste für Gutschriften nur einen Klassifizierungseintrag. Für Gutschriften wurde keine eigene Transformations-, Vorschau- oder Extraktionskomponente gemeldet. Es kann eine gemeinsam genutzte Zuordnung oder eine Ausweichzuordnung greifen; testen Sie daher eine repräsentative Gutschrift, bevor Sie sich darauf verlassen.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/uruguay-cfe-preview.png" alt="Uruguay CFE Rechnungsvorschau in DocBits"><figcaption><p>Standard-Vorschau in DocBits für eine Uruguay-CFE-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Uruguay](uruguay.md)
* [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md)
