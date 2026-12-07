---
description: PARAGUAY SIFEN elektronische Dokumentenunterstützung in DocBits (DTE, SIFEN und SIFEN 150)
---

# 🇵🇾 PARAGUAY SIFEN

Verwenden Sie diese Seite, wenn paraguayische Lieferanten elektronische Rechnungen als XML senden. DocBits liest das XML und verwendet es für die Vorschau und die Rechnungsfelder. Diese Seite behandelt die Einträge DTE, SIFEN und SIFEN 150.

{% hint style="info" %}
Die drei Einträge sind nicht austauschbar. Prüfen Sie daher, welcher zu Ihrer Datei passt. Das Lesen einer Datei übermittelt nichts an SIFEN, und eine erfolgreich gelesene Datei ist kein Nachweis dafür, dass SIFEN sie angenommen hat.
{% endhint %}

| Eigenschaft | Wert |
| ----------- | ---- |
| **Land / Region** | Paraguay |
| **Dokumenttypen** | Rechnung, Gutschrift, Belastungsanzeige, Quellensteuerbeleg |
| **Format** | XML |
| **Standard** | SIFEN (Sistema Integrado de Facturación Electrónica Nacional) / DTE (Documento Tributario Electrónico) |

## Einträge und Versionen

| Genaue Formatbezeichnung | Bedeutung | Dokumenttypen |
| --- | --- | --- |
| `PARAGUAY DTE` | Paraguayisches elektronisches Steuerdokument (DTE), geregelt durch die Subsecretaría de Estado de Tributación (SET). Deckt elektronische Rechnungen und Gutschriften mit RUC-Steuerkennung und Steuerkategorien ab. | Rechnung, Gutschrift |
| `PARAGUAY SIFEN` | SIFEN ist das nationale integrierte System für elektronische Rechnungen, das die SET betreibt. Elektronische Dokumente werden zur Validierung an SIFEN übermittelt und erhalten einen eindeutigen Kontrollcode (CDC). | Rechnung, Gutschrift, Belastungsanzeige, Quellensteuerbeleg |
| `PARAGUAY SIFEN 150` | Schemaversion 150 von SIFEN mit aktualisierten Validierungsregeln und Feldanforderungen. | Rechnung, Gutschrift |

## So verarbeitet DocBits das Format

Für Rechnungen hat jeder Eintrag Klassifizierung, Transformation, Vorschau und Extraction Paths. Die [Anleitung Paraguay](paraguay.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Gutschriften: Für `PARAGUAY DTE` und `PARAGUAY SIFEN` enthält die Regelliste für Gutschriften nur einen Klassifizierungseintrag, `PARAGUAY SIFEN 150` hat keinen. Für Gutschriften wurde keine eigene Transformations-, Vorschau- oder Extraktionskomponente gemeldet. Es kann eine gemeinsam genutzte oder eine Ausweichzuordnung greifen. Testen Sie daher eine repräsentative Gutschrift, bevor Sie sich darauf verlassen.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/paraguay-sifen-preview.png" alt="Vorschau einer Paraguay-SIFEN-Rechnung in DocBits"><figcaption><p>Standard-DocBits-Vorschau einer Paraguay-SIFEN-Rechnung</p></figcaption></figure>

## Verwandte Seiten

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Paraguay](paraguay.md)
