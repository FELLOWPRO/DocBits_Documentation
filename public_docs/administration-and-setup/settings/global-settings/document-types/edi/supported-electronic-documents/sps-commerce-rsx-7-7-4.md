---
description: Unterstützung für das elektronische Dokument SPS COMMERCE RSX 7.7.4 in DocBits
---

# SPS COMMERCE RSX 7.7.4

Verwenden Sie diese Seite, wenn Handelspartner Einzelhandelstransaktionen als SPS-Commerce-RSX-Dateien (Retail Standard XML) senden. DocBits liest das XML und verwendet es für die Vorschau und die Dokumentfelder.

{% hint style="info" %}
SPS Commerce RSX ist ein XML-Format für den Einzelhandel, kein Peppol-Format. Die Dateiverarbeitung selbst stellt keine Verbindung zu Handelspartnern bereit.
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | International (vorwiegend Nordamerika) |
| **Dokumenttypen** | Rechnung (810), Bestellung (850), ASN (856) |
| **Format** | XML |
| **Standard** | SPS Commerce RSX 7.7.4 (Retail Standard XML) |

SPS Commerce RSX (Retail Standard XML) 7.7.4 ist ein Standard für die Übersetzung von EDI in XML, der in der Lieferkette des Einzelhandels verwendet wird. Er stellt gängige EDI-Transaktionen als XML dar, darunter Rechnungen (810), Bestellungen (850) und Lieferavis (Advance Ship Notice, 856).

## So verarbeitet DocBits das Format

DocBits hat für diesen Standard einen eigenen Formateintrag (genaue Bezeichnung: `SPS COMMERCE RSX 7.7.4`). Rechnung, Bestellung, Lieferavis, Bestellbestätigung und Bestelländerung haben jeweils einen eigenen Regeleintrag mit Klassifizierung, Transformation, Vorschau und Extraktionspfaden. Die [Anleitung International](international.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Verwandte Themen

* [Unterstützte elektronische Dokumente](./)
* [Anleitung International](international.md)
