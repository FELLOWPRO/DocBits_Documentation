---
description: Unterstützung für das elektronische Dokument TURKEY E-ARSIV in DocBits
---

# 🇹🇷 TURKEY E-ARSIV

Verwenden Sie diese Seite, wenn Sie e-Arşiv-Rechnungen aus der Türkei erhalten. DocBits liest das UBL-TR-XML und verwendet es für die Vorschau und die Rechnungsfelder.

{% hint style="info" %}
Der Eintrag nennt keine bestimmte UBL-TR-Veröffentlichung; prüfen Sie daher das Profil und die Dokumentstruktur Ihrer Datei. Das Einlesen einer Datei übermittelt nichts an die GİB, und eine erfolgreich gelesene Datei ist kein Nachweis, dass die GİB sie akzeptiert hat.
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Türkei |
| **Dokumenttypen** | Archivrechnung |
| **Format** | UBL-TR XML |
| **Standard** | e-Arşiv Fatura (GİB - Revenue Administration) |
| **Empfänger** | Nicht im e-Fatura-System registriert |

Turkey e-Arşiv (e-Archive) ist das elektronische Rechnungsformat für Rechnungen an Empfänger, die nicht im türkischen e-Fatura-System registriert sind. e-Arşiv-Rechnungen werden auf der Plattform der GİB (Gelir İdaresi Başkanlığı) gespeichert und können den Empfängern als PDF oder in Papierform zugestellt werden. DocBits verarbeitet das UBL-TR-XML-Format.

## So verarbeitet DocBits das Format

DocBits hat für diesen Standard einen eigenen Formateintrag (genaue Bezeichnung: `TURKEY E-ARSIV`). Für Rechnungen sind Klassifizierung, Transformation, Vorschau und Extraktionspfade vorhanden. Die [Anleitung Türkei](turkey.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/turkey-e-arsiv-preview.png" alt="Turkey E-Arsiv Rechnungsvorschau in DocBits"><figcaption><p>Standard-Vorschau in DocBits für eine Turkey-E-Arsiv-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Türkei](turkey.md)
* [TURKEY E-FATURA](turkey-e-fatura.md)
