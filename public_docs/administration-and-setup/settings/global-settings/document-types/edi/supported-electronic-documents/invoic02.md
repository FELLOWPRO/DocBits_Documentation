---
description: INVOIC02 elektronische Dokumentenunterstützung in DocBits
---

# INVOIC02

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Diese Seite behandelt nur die Nachricht INVOIC (Rechnung). Bestell-, Antwort- und Lieferavis-Nachrichten verwenden andere Zuordnungen. DocBits liest die Datei; es stellt weder einen Peppol-Zugangspunkt noch eine Verbindung zu Handelspartnern bereit. Länderübersicht: [International](international.md).
{% endhint %}

| Eigenschaft          | Wert                    |
| -------------------- | ----------------------- |
| **Land / Region**    | International           |
| **Dokumenttypen**    | Rechnung                |
| **Format**           | EDIFACT                 |
| **Standard**         | UN/EDIFACT INVOIC D.02B |

INVOIC02 ist eine UN/EDIFACT-Rechnungsnachricht auf Basis der Verzeichnisversion D.02B. EDIFACT (Electronic Data Interchange for Administration, Commerce and Transport) ist ein weit verbreiteter EDI-Standard in Logistik, Handel und Fertigung. DocBits analysiert die EDIFACT-Segmentstruktur und extrahiert Kopf-, Positions- und Summenfelder.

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

<figure><img src="../../../../../../.gitbook/assets/invoic02-preview.png" alt="INVOIC02-Rechnungsvorschau in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine INVOIC02-Rechnung</p></figcaption></figure>

## Verwandte Seiten

* [Unterstützte elektronische Dokumente](./)
