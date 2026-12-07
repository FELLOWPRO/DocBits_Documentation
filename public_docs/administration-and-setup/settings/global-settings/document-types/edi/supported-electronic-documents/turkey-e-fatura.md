---
description: Unterstützung für das elektronische Dokument TURKEY E-FATURA in DocBits
---

# 🇹🇷 TURKEY E-FATURA

Verwenden Sie diese Seite, wenn Sie e-Fatura-Rechnungen von registrierten türkischen Steuerpflichtigen erhalten. DocBits liest das UBL-TR-XML und verwendet es für die Vorschau und die Rechnungsfelder.

{% hint style="info" %}
Der Eintrag nennt keine bestimmte UBL-TR-Veröffentlichung; prüfen Sie daher das Profil und die Dokumentstruktur Ihrer Datei. Das Einlesen einer Datei übermittelt nichts an die GİB, und eine erfolgreich gelesene Datei ist kein Nachweis, dass die GİB sie akzeptiert hat.
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Türkei |
| **Dokumenttypen** | Rechnung, Gutschrift |
| **Format** | UBL-TR XML |
| **Standard** | e-Fatura (GİB - Revenue Administration) |
| **Empfänger** | Registrierter e-Fatura-Steuerpflichtiger |

Turkey e-Fatura ist der primäre elektronische Rechnungsstandard, den die GİB (Revenue Administration) für B2B-Transaktionen zwischen registrierten Steuerpflichtigen vorschreibt. Rechnungen werden über registrierte Integratoren und die GİB-Plattform ausgetauscht. Das Format verwendet UBL-TR, die lokalisierte türkische Variante von UBL, mit türkischen Spezialfeldern für die Steueridentifikation über TCKN/VKN.

## So verarbeitet DocBits das Format

DocBits hat für diesen Standard einen eigenen Formateintrag (genaue Bezeichnung: `TURKEY E-FATURA`). Für Rechnungen sind Klassifizierung, Transformation, Vorschau und Extraktionspfade vorhanden. Die [Anleitung Türkei](turkey.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Gutschriften: Die Regelliste enthält für dieses Format keinen eigenen Gutschrifteintrag. Eine Transformation kann eine Gutschrift über die Rechnungszuordnung klassifizieren; testen Sie daher eine repräsentative Gutschrift, bevor Sie sich darauf verlassen.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/turkey-e-fatura-preview.png" alt="Turkey E-Fatura Rechnungsvorschau in DocBits"><figcaption><p>Standard-Vorschau in DocBits für eine Turkey-E-Fatura-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Türkei](turkey.md)
* [TURKEY E-ARSIV](turkey-e-arsiv.md)
