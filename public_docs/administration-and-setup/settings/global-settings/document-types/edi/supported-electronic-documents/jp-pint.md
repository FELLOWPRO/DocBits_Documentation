---
description: JP PINT elektronische Dokumentenunterstützung in DocBits
---

# 🇯🇵 JP PINT

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Self-Billing ist eine Variante des Geschäftsprozesses, keine Sprachauswahl. Prüfen Sie die Customization-Kennung und die konfigurierte Variante. Länderübersicht: [Japan](japan.md).
{% endhint %}

| Eigenschaft          | Wert                                           |
| -------------------- | ---------------------------------------------- |
| **Land / Region**    | Japan                                          |
| **Dokumenttypen**    | Rechnung                                       |
| **Format**           | UBL 2.1 XML                                    |
| **Standard**         | JP PINT (Peppol International Model for Japan) |

JP PINT ist die japanische Umsetzung des Peppol-International-Rechnungsmodells (PINT). Es passt den globalen Peppol-Standard an die japanischen Geschäftsanforderungen an, einschließlich der Unterstützung des mit dem überarbeiteten Verbrauchsteuergesetz eingeführten Qualified Invoice System (適格請求書).

## Self-Billing

DocBits hat außerdem einen Eintrag **JP PINT Self-Billing** für die Self-Billing-Variante. Beim Self-Billing stellt der Käufer die Rechnung im Namen des Lieferanten aus, wie es das japanische Steuerrecht unter bestimmten Bedingungen erlaubt. Der Eintrag folgt derselben JP-PINT-Struktur mit vertauschten Rollen der Parteien und wird in DocBits als Self-Billed Invoice angezeigt. Self-Billing ist eine Variante des Geschäftsprozesses, keine Sprachauswahl: Prüfen Sie die Customization-Kennung in Ihrer Datei, um zu erkennen, welche Variante zutrifft.

## Wo Sie es finden

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie den Dokumenttyp aus und öffnen Sie **E-Doc**. Dort sehen Sie die drei Schritte, die DocBits für dieses Format ausführt (Transformation, Extraction Paths, Preview). Siehe [Elektronische Dokumente und EDI-Konfiguration](../README.md).

## Was DocBits bietet

| Komponente       | Status         |
| ---------------- | -------------- |
| Vorschau         | ✅ Unterstützt |
| Feldextraktion   | ✅ Unterstützt |
| Transformation   | ✅ Unterstützt |

Dies sind die Schritte, die DocBits für dieses Format bereitstellt. Sie bestätigen weder eine digitale Signatur noch die Annahme durch eine Steuerbehörde oder ein Netzwerk. Testen Sie vor dem Produktivstart repräsentative Dateien Ihrer eigenen Handelspartner.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/jp-pint-preview.png" alt="JP-PINT-Rechnungsvorschau in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine japanische JP-PINT-Rechnung</p></figcaption></figure>

## Verwandte Seiten

* [Japan](japan.md)
* [Unterstützte elektronische Dokumente](./)
