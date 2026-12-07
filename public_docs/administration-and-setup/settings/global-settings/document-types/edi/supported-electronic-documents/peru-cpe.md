---
description: PERU CPE elektronische Dokumentenunterstützung in DocBits (UBL 2.0, UBL 2.1 und Factura Electrónica)
---

# 🇵🇪 PERU CPE

Verwenden Sie diese Seite, wenn peruanische Lieferanten elektronische Zahlungsbelege (CPE) als UBL-XML senden. DocBits liest das XML und verwendet es für die Vorschau und die Rechnungsfelder. Diese Seite behandelt die Einträge CPE, CPE UBL 2.0, CPE UBL 2.1 und Factura Electrónica.

{% hint style="info" %}
Prüfen Sie, welche UBL-Version und Dokumentstruktur Ihre Datei angibt, und vergleichen Sie sie mit den Einträgen unten. Das Lesen einer Datei übermittelt nichts an die SUNAT, und eine erfolgreich gelesene Datei ist kein Nachweis dafür, dass die SUNAT sie angenommen hat.
{% endhint %}

| Eigenschaft | Wert |
| ----------- | ---- |
| **Land / Region** | Peru |
| **Dokumenttypen** | Rechnung, Gutschrift, Belastungsanzeige |
| **Format** | UBL XML (2.0 und 2.1) |
| **Standard** | CPE (Comprobante de Pago Electrónico) |

## Einträge und Versionen

| Genaue Formatbezeichnung | Bedeutung | Dokumenttypen |
| --- | --- | --- |
| `PERU CPE` | Generischer Eintrag. CPE ist der peruanische Standard für elektronische Zahlungsbelege, der von der SUNAT geregelt wird; DocBits unterstützt die UBL-Versionen 2.0 und 2.1, die in Peru für elektronische Rechnungen verwendet werden. | Rechnung, Gutschrift, Belastungsanzeige |
| `PERU CPE UBL 2.0` | Das frühere UBL-basierte Format. Die SUNAT ist auf UBL 2.1 umgestiegen, viele bestehende Dokumente verwenden jedoch noch diese Version. | Rechnung, Gutschrift, Belastungsanzeige |
| `PERU CPE UBL 2.1` | Das aktuelle Format. Verwendet OASIS UBL 2.1 mit peruanischen Erweiterungen für die RUC-Kennung, die IGV-Berechnung (Umsatzsteuer) und die Einbehalte detracción/retención. | Rechnung, Gutschrift, Belastungsanzeige |
| `PERU FACTURA ELECTRONICA` | Der Dokumenttyp elektronische Rechnung im CPE-System der SUNAT (Dokumenttypcode 01, Factura) mit Serie, fortlaufender Nummer und elektronischer Signatur. | Rechnung |

## So verarbeitet DocBits das Format

Für Rechnungen hat jeder Eintrag Klassifizierung, Transformation, Vorschau und Extraction Paths. Die [Anleitung Peru](peru.md) listet die genauen Konfigurationskomponenten auf. Um zu entscheiden, welcher Eintrag zutrifft, lesen Sie den Namespace, die Schema- oder Customization-Kennung und die angegebene Version in der Datei. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Gutschriften und Belastungsanzeigen sind als Dokumenttypen der CPE-Einträge aufgeführt. Die Regelliste enthält nur Rechnungseinträge. Testen Sie daher repräsentative Gutschriften und Belastungsanzeigen, bevor Sie sich darauf verlassen.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/peru-cpe-preview.png" alt="Vorschau einer Peru-CPE-Rechnung in DocBits"><figcaption><p>Standard-DocBits-Vorschau einer Peru-CPE-Rechnung</p></figcaption></figure>

## Verwandte Seiten

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Peru](peru.md)
