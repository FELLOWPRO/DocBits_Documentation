---
description: Unterstützung für China Fapiao (FAPIAO, E-FAPIAO, Allgemeine Mehrwertsteuerrechnung, Spezielle Mehrwertsteuerrechnung) elektronische Dokumente in DocBits
---

# 🇨🇳 China Fapiao

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Der dokumentierte Adapter verwendet den XML-Namespace urn:china:tax:fapiao:1.0. Gehen Sie nicht davon aus, dass jeder native OFD-, PDF- oder Steuerplattform-Export diesem Schema folgt. Länderübersicht: [China](china.md).
{% endhint %}

| Eigenschaft | Wert |
|----------|-------|
| **Land / Region** | China |
| **Dokumenttypen** | Allgemeine Umsatzsteuerrechnung (普通发票), spezielle Umsatzsteuerrechnung (专用发票), E-Fapiao |
| **Format** | XML |
| **Standard** | Fapiao (发票), State Taxation Administration |
| **Locale** | `zh_CN` |

Der Katalog enthält Fapiao, E-Fapiao, General VAT Invoice und Special VAT Invoice.

| fapiao_type-Wert | Dokumenttyp |
|-------------------|--------------|
| 普通发票 | General VAT Invoice (FAPIAO / GENERAL VAT INVOICE) |
| 专用发票 | Special VAT Invoice (SPECIAL VAT INVOICE) |
| 电子发票 | E-Fapiao (E-FAPIAO) |

## Wo Sie es finden

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie den Dokumenttyp aus und öffnen Sie **E-Doc**. Dort sehen Sie die drei Schritte, die DocBits für dieses Format ausführt (Transformation, Extraction Paths, Preview). Siehe [Elektronische Dokumente und EDI-Konfiguration](../README.md).

## Was DocBits bietet

| Komponente | Status |
|-----------|--------|
| Vorschau | ✅ Unterstützt |
| Feldextraktion | ✅ Unterstützt |
| Transformation | ✅ Unterstützt |

Dies sind die Schritte, die DocBits für dieses Format bereitstellt. Sie bestätigen weder eine digitale Signatur noch die Annahme durch eine Steuerbehörde oder ein Netzwerk. Testen Sie vor dem Produktivstart repräsentative Dateien Ihrer eigenen Handelspartner.

## Standardvorschau

<figure><img src="../../../../../../.gitbook/assets/china-fapiao-preview.png" alt="Vorschau einer China Fapiao General VAT Invoice in DocBits"><figcaption><p>Standard DocBits-Vorschau für eine China Fapiao General VAT Invoice (普通发票)</p></figcaption></figure>

## Feldzuordnung

Die Tabellen zeigen, wo DocBits jeden Wert in der XML-Datei liest (Spalte XPath). Die meisten Leser benötigen nur die erste und die letzte Spalte: das DocBits-Feld und den zugehörigen Hinweis.

### Kopffelder

| DocBits-Feld | XML-Quellelement | Hinweise |
|---|---|---|
| `invoice_id` | `fapiao_head/fapiao_number` | Fapiao-Nummer — 8 Ziffern (发票号码) |
| `invoice_date` | `fapiao_head/issue_date` | Ausstellungsdatum (ISO 8601) |
| `currency` | Fest: `CNY` | Immer Chinesischer Yuan Renminbi |
| `total_amount` | `total/total_with_tax` | Gesamtbetrag inkl. MwSt. (价税合计) |
| `net_amount` | `total/total_amount` | Nettobetrag exkl. MwSt. (金额) |
| `tax_amount` | `total/total_tax` | Gesamter MwSt.-Betrag (税额) |
| `supplier_name` | `seller/name` | Name des Verkäuferunternehmens (销售方名称) |
| `supplier_id` | `seller/taxpayer_id` | Steuernummer des Verkäufers — 18 Zeichen (纳税人识别号) |
| `supplier_address` | `seller/address` | Adresse des Verkäufers |
| `supplier_country` | Fest: `CN` | Immer China |
| `iban` | `seller/bank_account` | Bankkontonummer des Verkäufers |
| `buyer_name` | `buyer/name` | Name des Käuferunternehmens (购买方名称) |
| `buyer_id` | `buyer/taxpayer_id` | Steuernummer des Käufers (纳税人识别号) |
| `buyer_address` | `buyer/address` | Adresse des Käufers |
| `buyer_country` | Fest: `CN` | Immer China |

### Positionstabelle (`INVOICE_TABLE`)

Zeilenpfad: `items/item`

| Spalte | XML-Quellelement | Hinweise |
|---|---|---|
| `POSITION` | `seq` | Positionsfolgenummer |
| `DESCRIPTION` | `name` + `spec` | Artikelbezeichnung und Spezifikation (verknüpft) |
| `QUANTITY` | `quantity` | Menge |
| `UNIT` | `unit` | Maßeinheit (z. B. 箱, 台, 项) |
| `UNIT_PRICE` | `unit_price` | Einzelpreis exkl. MwSt. |
| `VAT_RATE` | `tax_rate` | MwSt.-Satz in % (typischerweise 6 %, 9 % oder 13 %) |
| `VAT` | `tax_amount` | MwSt.-Betrag pro Position |
| `NET_AMOUNT` | `amount` | Positionsgesamt exkl. MwSt. |

## Klassifikationsregeln

DocBits erkennt China Fapiao-Dokumente durch Abgleich des XML-Namespace und des `fapiao_type`:

| Elektronischer Dokumenttyp | Muster |
|--------------------------|---------|
| CHINA GENERAL VAT INVOICE | `urn:china:tax:fapiao:1.0` + `<fapiao_type>普通发票</fapiao_type>` |
| CHINA SPECIAL VAT INVOICE | `urn:china:tax:fapiao:1.0` + `<fapiao_type>专用发票</fapiao_type>` |
| CHINA E-FAPIAO | `urn:china:tax:fapiao:1.0` + `<fapiao_type>电子发票</fapiao_type>` |

Das Wurzelelement ist `<fapiao>` mit dem Namespace `urn:china:tax:fapiao:1.0`. Die Klassifikation verwendet das Prinzip **First-Match-Wins**, sortiert nach Musterlänge (längste zuerst).

## Siehe auch

* [eDocs-Formate, Versionen und Länderanleitungen](README.md)
* [Unterstützte elektronische Dokumente](./)
