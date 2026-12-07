---
description: EHF INVOICE 3.0 elektronische Dokumentenunterstützung in DocBits
---

# 🇳🇴 EHF INVOICE 3.0

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Wählen Sie die Zuordnung für den tatsächlichen Geschäftsdokumenttyp. Eine Bestellung oder Versandanzeige ist keine Rechnung. Länderübersicht: [Norwegen](norway.md).
{% endhint %}

| Eigenschaft | Wert |
| ----------- | ---- |
| **Land / Region** | Norwegen |
| **Dokumenttypen** | Rechnung, Gutschrift |
| **Format** | UBL 2.1 XML |
| **Standard** | EHF Invoice 3.0 (basierend auf Peppol BIS Billing 3.0) |

EHF (Elektronisk Handelsformat) Invoice 3.0 ist der norwegische E-Rechnungsstandard, der von der Agency for Public Management and eGovernment (Difi) gepflegt wird. Version 3.0 ist an Peppol BIS Billing 3.0 angelehnt, wodurch norwegische E-Rechnungen im gesamten europäischen Peppol-Netzwerk interoperabel sind.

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

<figure><img src="../../../../../../.gitbook/assets/ehf-invoice-3-0-preview.png" alt="Vorschau von EHF Invoice 3.0 in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine norwegische EHF Invoice 3.0</p></figcaption></figure>

## Verwandte Themen

* [Unterstützte elektronische Dokumente](./)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
