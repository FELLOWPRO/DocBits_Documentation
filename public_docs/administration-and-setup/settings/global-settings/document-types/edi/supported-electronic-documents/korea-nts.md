---
description: KOREA NTS elektronische Dokumentenunterstützung in DocBits
---

# 🇰🇷 KOREA NTS

Verwenden Sie diese Seite, wenn Sie koreanische Steuerdokumente in der XML-Struktur des National Tax Service (NTS) erhalten. DocBits liest das XML als strukturierte Daten und verwendet es für die Vorschau und die Rechnungsfelder.

{% hint style="info" %}
DocBits liest die Datei, zeigt sie in der Vorschau an und füllt die Rechnungsfelder. Es übermittelt nichts an die koreanische Steuerplattform, und eine erfolgreich gelesene Datei ist kein Nachweis dafür, dass die koreanische Steuerplattform sie angenommen hat. Korea NTS und [Korea E-Tax Invoice](korea-e-tax-invoice.md) sind getrennte Einträge ohne Versionsnummer. Vergleichen Sie daher die XML-Struktur Ihrer Datei mit dem Eintrag.
{% endhint %}

| Eigenschaft          | Wert                       |
| -------------------- | -------------------------- |
| **Land / Region**    | Südkorea                   |
| **Dokumenttypen**    | Steuerrechnung, Kassenbeleg |
| **Format**           | XML                        |
| **Standard**         | NTS (National Tax Service) |

Korea NTS bezeichnet das übergreifende System für elektronische Dokumente der nationalen Steuerbehörde (National Tax Service), das Steuerrechnungen, Kassenbelege und weitere steuerrelevante Dokumente umfasst. DocBits verarbeitet NTS-Dokumente und extrahiert alle Standardfelder, darunter Unternehmensregistrierungsnummern, Lieferwerte und Steuerbeträge.

## So verarbeitet DocBits das Format

DocBits hat einen eigenen Formateintrag für diesen Standard (genaue Bezeichnung: `KOREA NTS`). Für Rechnungen stehen Klassifizierung, Transformation, Vorschau und Extraction Paths zur Verfügung. Die [Anleitung Südkorea](korea.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Der Eintrag hat keine Versionsnummer. Gleichen Sie die tatsächliche XML-Struktur Ihrer Datei ab und testen Sie repräsentative Dokumente.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/korea-nts-preview.png" alt="Korea-NTS-Rechnungsvorschau in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine Korea-NTS-Rechnung</p></figcaption></figure>

## Verwandte Seiten

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Südkorea](korea.md)
* [Korea E-Tax Invoice](korea-e-tax-invoice.md)
