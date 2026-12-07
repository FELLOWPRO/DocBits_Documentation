---
description: Unterstützung für das elektronische Dokument URUGUAY E-NOTA CREDITO in DocBits
---

# 🇺🇾 URUGUAY E-NOTA CREDITO

{% hint style="info" %}
Verwenden Sie diesen Eintrag für Gutschriften, die im CFE-System Uruguays ausgestellt wurden. Die vollständige Liste der uruguayischen Formate, Versionen und die Konfigurationsprüfung finden Sie in der Länderanleitung: [Uruguay](uruguay.md).
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Uruguay |
| **Dokumenttypen** | Gutschrift (e-Nota de Crédito) |
| **Format** | XML |
| **Standard** | e-Nota de Crédito (CFE-Typ 112) |

Uruguay e-Nota de Crédito ist die elektronische Gutschrift innerhalb des CFE-Systems und wird über den Typcode 112 identifiziert. Sie dient dazu, zuvor ausgestellte e-Facturas zu korrigieren oder zu stornieren, und muss auf das ursprüngliche Dokument verweisen.

## Was DocBits damit macht

DocBits erkennt das Dokument als Gutschrift (eigene Klassifizierung). Feldextraktion, Transformation und Vorschau nutzen die gemeinsamen Rechnungspfade; für diese Bezeichnung gibt es kein eigenes Gutschrift-Paket. Prüfen Sie vor dem produktiven Einsatz mit einer repräsentativen Datei, dass die in Ihrer Organisation tatsächlich verwendete Rechnungs- oder Gutschriftzuordnung die richtigen Werte liefert (Beträge, Steuer, Verweis auf die ursprüngliche e-Factura). Der zugehörige Eintrag [URUGUAY CFE](uruguay-cfe.md) behandelt die Rechnung selbst.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/uruguay-e-nota-credito-preview.png" alt="Uruguay E-Nota Credito Rechnungsvorschau in DocBits"><figcaption><p>Standard-Vorschau in DocBits für eine Uruguay-E-Nota-Credito-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [Länderanleitung Uruguay](uruguay.md)
* [URUGUAY CFE](uruguay-cfe.md)
* [Unterstützte elektronische Dokumente](./)
