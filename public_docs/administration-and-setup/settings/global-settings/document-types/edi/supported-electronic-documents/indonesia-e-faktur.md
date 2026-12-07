---
description: INDONESIA E-FAKTUR elektronische Dokumentenunterstützung in DocBits
---

# 🇮🇩 INDONESIA E-FAKTUR

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Der Eintrag nennt keine Versionsnummer. Bestätigen Sie die tatsächliche XML-Nutzlast; eine gedruckte Rechnung oder ein QR-Bild belegt keine XML-Unterstützung. Länderübersicht: [Indonesien](indonesia.md).
{% endhint %}

| Eigenschaft | Wert |
| ----------- | ---- |
| **Land / Region** | Indonesien |
| **Dokumenttypen** | Steuerrechnung (Faktur Pajak) |
| **Format** | XML/CSV |
| **Standard** | e-Faktur (DJP - Direktorat Jenderal Pajak) |

e-Faktur ist das indonesische elektronische Steuerrechnungssystem der Steuerbehörde (Directorate General of Taxes, DJP). Es ist für alle PKP-Steuerpflichtigen (Pengusaha Kena Pajak) verpflichtend und umfasst die Seriennummer NSFP (Nomor Seri Faktur Pajak), die Steuerkennungen NPWP sowie PPN-Berechnungen (Umsatzsteuer).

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

<figure><img src="../../../../../../.gitbook/assets/indonesia-e-faktur-preview.png" alt="Vorschau einer indonesischen E-Faktur-Rechnung in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine indonesische E-Faktur-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [Unterstützte elektronische Dokumente](./)
