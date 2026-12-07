---
description: FATTURAPA elektronische Dokumentenunterstützung in DocBits
---

# 🇮🇹 FATTURAPA

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Die Familienbezeichnung bestätigt weder jede FatturaPA-Version noch die Übermittlung über SDI. Prüfen Sie das Quellschema und die Anforderungen des Empfängers. Länderübersicht: [Italien](italy.md).
{% endhint %}

| Eigenschaft | Wert |
| ----------- | ---- |
| **Land / Region** | Italien |
| **Dokumenttypen** | Rechnung, Gutschrift, Vereinfachte Rechnung |
| **Format** | XML (FatturaPA 1.2.x) |
| **Standard** | FatturaPA (SDI) |

FatturaPA ist der italienische E-Rechnungsstandard, der von der Agenzia delle Entrate vorgeschrieben ist. Seit Januar 2019 müssen alle Rechnungen zwischen italienischen Unternehmen über das Sistema di Interscambio (SDI) übermittelt werden. DocBits verarbeitet FatturaPA-XML-Dokumente und extrahiert alle Kopf- und Positionsfelder.

## Wo Sie es finden

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie den Dokumenttyp aus und öffnen Sie **E-Doc**. Dort sehen Sie die drei Schritte, die DocBits für dieses Format ausführt (Transformation, Extraction Paths, Preview). Siehe [Elektronische Dokumente und EDI-Konfiguration](../README.md).

## Was DocBits bietet

| Komponente | Status |
| ---------- | ------ |
| Vorschau | ✅ Unterstützt |
| Feldextraktion | ✅ Unterstützt |
| Transformation | ✅ Unterstützt |

Dies sind die Schritte, die DocBits für dieses Format bereitstellt. Sie bestätigen weder eine digitale Signatur noch die Annahme durch eine Steuerbehörde oder ein Netzwerk. Testen Sie vor dem Produktivstart repräsentative Dateien Ihrer eigenen Handelspartner.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/fatturapa-preview.png" alt="Vorschau einer FatturaPA-Rechnung in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine italienische FatturaPA-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [Unterstützte elektronische Dokumente](./)
