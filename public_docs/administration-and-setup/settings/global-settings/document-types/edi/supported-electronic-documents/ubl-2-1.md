---
description: Unterstützung für das elektronische Dokument UBL 2.1 in DocBits
---

# UBL 2.1

Verwenden Sie diese Seite für generische UBL-2.1-Dateien, die zu keinem länderspezifischen Standard gehören. DocBits liest das UBL-XML und verwendet es für die Vorschau und die Dokumentfelder.

{% hint style="info" %}
UBL 2.1 ist eine Syntax, kein nationales Profil. Trägt Ihre Datei eine nationale oder Peppol-Profilkennung, verwenden Sie den passenden Eintrag, etwa [Peppol BIS 3.0](peppol-bis-3-0.md), [OIOUBL 2.1](oioubl-2-1.md) oder [SI-UBL 2.0](si-ubl-2-0.md). Das Einlesen einer Datei verbindet Sie nicht mit dem Peppol-Netzwerk; ein Zugangspunkt (Access Point) ist eine separate Verbindung.
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | International |
| **Dokumenttypen** | Rechnung, Gutschrift, Bestellung, Lieferavis |
| **Format** | UBL 2.1 XML |
| **Standard** | OASIS UBL 2.1 (Universal Business Language) |

UBL 2.1 (Universal Business Language) ist der offene OASIS-Standard für Geschäftsdokumente. Er bildet die Grundlage vieler nationaler E-Rechnungsstandards, darunter Peppol BIS, XRechnung (UBL-Variante), OIOUBL und SI-UBL. DocBits verarbeitet generische UBL-2.1-Rechnungen, die keinem länderspezifischen Standard entsprechen.

Für UBL 2.1 gibt es folgende Einträge:

| Genaue Formatbezeichnung | Dokumenttyp |
| --- | --- |
| `UBL 2.1` | Rechnung |
| `UBL 2.1 CREDITNOTE` | Gutschrift |
| `UBL 2.1 ORDER` | Bestellung |
| `UBL 2.1 ORDER RESPONSE` | Bestellantwort |
| `UBL 2.1 DESPATCH ADVICE` | Lieferavis (Lieferschein) |

## So verarbeitet DocBits das Format

DocBits hat für diesen Standard einen eigenen Formateintrag (genaue Bezeichnung: `UBL 2.1`). Für jeden UBL-Dokumenttyp gibt es einen eigenen Eintrag (siehe die Tabelle oben). Die [Anleitung International](international.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/ubl-2-1-preview.png" alt="UBL 2.1 Rechnungsvorschau in DocBits"><figcaption><p>Standard-Vorschau in DocBits für eine UBL-2.1-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [Unterstützte elektronische Dokumente](./)
* [Anleitung International](international.md)
