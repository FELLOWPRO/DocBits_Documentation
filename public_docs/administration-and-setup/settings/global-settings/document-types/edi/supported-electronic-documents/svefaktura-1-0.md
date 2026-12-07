---
description: Unterstützung für das elektronische Dokument SVEFAKTURA 1.0 in DocBits
---

# 🇸🇪 SVEFAKTURA 1.0

Verwenden Sie diese Seite, wenn schwedische Lieferanten noch Svefaktura-1.0-Dateien senden. DocBits liest das UBL-XML und verwendet es für die Vorschau und die Rechnungsfelder.

{% hint style="info" %}
Svefaktura 1.0 ist ein älteres Format. Halten Sie es getrennt von [Peppol BIS Billing 3.0](peppol-bis-3-0.md) und prüfen Sie, welches Profil der Empfänger erwartet.
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Schweden |
| **Dokumenttypen** | Rechnung |
| **Format** | UBL XML |
| **Standard** | Svefaktura 1.0 |

Svefaktura 1.0 ist das schwedische E-Rechnungsformat auf UBL-Basis, das vom schwedischen Verband der Kommunen und Regionen (SFTI) gepflegt wird. Auch wenn die schwedische E-Rechnung inzwischen auf Peppol BIS umgestiegen ist, wird Svefaktura 1.0 weiterhin verwendet und für die Verarbeitung älterer Dokumente unterstützt.

## So verarbeitet DocBits das Format

DocBits hat für diesen Standard einen eigenen Formateintrag (genaue Bezeichnung: `SVEFAKTURA 1.0`). Für Rechnungen sind Klassifizierung, Transformation, Vorschau und Extraktionspfade vorhanden. Die [Anleitung Schweden](sweden.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/svefaktura-1-0-preview.png" alt="Svefaktura 1.0 Rechnungsvorschau in DocBits"><figcaption><p>Standard-Vorschau in DocBits für eine schwedische Svefaktura-1.0-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Schweden](sweden.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
