---
description: KOREA E-TAX INVOICE elektronische Dokumentenunterstützung in DocBits
---

# 🇰🇷 KOREA E-TAX INVOICE

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Die Bezeichnungen nennen keine Version. Gleichen Sie die tatsächliche XML-Struktur ab und werten Sie die Extraktion nicht als Nachweis dafür, dass die Steuerplattform das Dokument angenommen hat. Länderübersicht: [Südkorea](korea.md).
{% endhint %}

| Eigenschaft          | Wert                               |
| -------------------- | ---------------------------------- |
| **Land / Region**    | Südkorea                           |
| **Dokumenttypen**    | Steuerrechnung                     |
| **Format**           | XML                                |
| **Standard**         | Korean E-Tax Invoice (NTS HomeTax) |

Korea E-Tax Invoice ist der Standard für elektronische Steuerrechnungen, der von der nationalen Steuerbehörde (NTS) über das System HomeTax betrieben wird. Unternehmen müssen für B2B-Transaktionen elektronische Steuerrechnungen ausstellen und an die NTS übermitteln. Das Format enthält die Unternehmensregistrierungsnummer, die Aufschlüsselung des Steuerbetrags und die NTS-Genehmigungsnummer.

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

<figure><img src="../../../../../../.gitbook/assets/korea-e-tax-invoice-preview.png" alt="Korea-e-Tax-Invoice-Vorschau in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine Korea e-Tax Invoice</p></figcaption></figure>

## Verwandte Seiten

* [Korea NTS](korea-nts.md) (umfassendere NTS-Dokumentfamilie, einschließlich Kassenbelegen)
* [Unterstützte elektronische Dokumente](./)
