---
description: Unterstützung für das elektronische Dokument VIETNAM E-INVOICE in DocBits
---

# 🇻🇳 VIETNAM E-INVOICE

{% hint style="info" %}
Vietnamesische E-Rechnungen stammen von unterschiedlichen Rechnungsanbietern und Steuerplattformen, und ihre XML-Struktur kann voneinander abweichen. Die Bezeichnung nennt keine Veröffentlichungsversion; prüfen Sie daher den Namespace und das Schema der Datei, die Sie erhalten. Zur Konfigurationsprüfung siehe die Länderanleitung: [Vietnam](vietnam.md).
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Vietnam |
| **Dokumenttypen** | Rechnung |
| **Format** | XML |
| **Standard** | Vietnamese E-Invoice (Dekret 123/2020, Rundschreiben 78/2021) |

Vietnam E-Invoice ist der Standard für elektronische Rechnungen, der von der General Department of Taxation gemäß Dekret 123/2020 und Rundschreiben 78/2021 vorgeschrieben wird. Unternehmen in Vietnam stellen E-Rechnungen aus, die an das System der Steuerbehörde übermittelt und dort validiert werden; jede Rechnung enthält einen eindeutigen Prüfcode. Verwenden Sie diesen Eintrag für XML-E-Rechnungen, die Sie von vietnamesischen Lieferanten erhalten. DocBits liest die Rechnungsdaten aus der XML-Datei.

## Unterstützungsstatus

| Komponente | Status |
| --- | --- |
| Vorschau | ✅ Unterstützt |
| Feldextraktion | ✅ Unterstützt |
| Transformation | ✅ Unterstützt |

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/vietnam-e-invoice-preview.png" alt="Vietnam E-Invoice Vorschau in DocBits"><figcaption><p>Standard-Vorschau in DocBits für eine Vietnam E-Invoice</p></figcaption></figure>

## Verwandte Themen

* [Länderanleitung Vietnam](vietnam.md)
* [Unterstützte elektronische Dokumente](./)
