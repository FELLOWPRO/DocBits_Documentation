---
description: KAZAKHSTAN ESF elektronische Dokumentenunterstützung in DocBits
---

# 🇰🇿 KAZAKHSTAN ESF

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Die Bezeichnung nennt keine Version. Bestätigen Sie das tatsächliche XML-Schema und schließen Sie aus der Extraktionsunterstützung nicht auf eine Übermittlung an die Steuerplattform. Länderübersicht: [Kasachstan](kazakhstan.md).
{% endhint %}

| Eigenschaft          | Wert                                                 |
| -------------------- | ---------------------------------------------------- |
| **Land / Region**    | Kasachstan                                           |
| **Dokumenttypen**    | Rechnung                                             |
| **Format**           | XML                                                  |
| **Standard**         | ESF (Электронные счета-фактуры / Electronic Invoice) |

Kazakhstan ESF (Электронные счета-фактуры) ist das elektronische Rechnungssystem des Komitees für Staatseinnahmen. Alle umsatzsteuerlich registrierten Unternehmen müssen elektronische Rechnungen über das Informationssystem ESF ausstellen. Die Dokumente enthalten die Steueridentifikation BIN/IIN und Umsatzsteuerberechnungen und sind digital signiert.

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

<figure><img src="../../../../../../.gitbook/assets/kazakhstan-esf-preview.png" alt="Kazakhstan-ESF-Rechnungsvorschau in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine kasachische ESF-Rechnung</p></figcaption></figure>

## Verwandte Seiten

* [Unterstützte elektronische Dokumente](./)
