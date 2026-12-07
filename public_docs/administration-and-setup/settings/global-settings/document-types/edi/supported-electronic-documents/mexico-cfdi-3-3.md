---
description: MEXICO CFDI 3.3 elektronische Dokumentenunterstützung in DocBits
---

# 🇲🇽 MEXICO CFDI 3.3

Verwenden Sie diese Seite für mexikanische CFDI-Dateien der Version 3.3. Diese Version wurde durch [CFDI 4.0](mexico-cfdi-4-0.md) abgelöst; Sie begegnen ihr hauptsächlich bei älteren Rechnungen.

{% hint style="info" %}
Prüfen Sie den Namespace, die Version und das Attribut `TipoDeComprobante` der Datei, um zu erkennen, welchen Dokumenttyp und welche Version Sie vorliegen haben. Eine Gutschrift wird nicht allein an einem negativen Betrag erkannt. Das Lesen einer Datei übermittelt nichts an das SAT, und eine erfolgreich gelesene Datei ist kein Nachweis dafür, dass das SAT sie angenommen hat.
{% endhint %}

| Eigenschaft          | Wert                                               |
| -------------------- | -------------------------------------------------- |
| **Land / Region**    | Mexiko                                             |
| **Dokumenttypen**    | Rechnung, Gutschrift, Zahlungsbeleg                |
| **Format**           | XML                                                |
| **Standard**         | CFDI 3.3 (Comprobante Fiscal Digital por Internet) |

CFDI 3.3 ist die frühere Generation des mexikanischen Standards für digitale Steuerbelege, herausgegeben von der SAT (Servicio de Administración Tributaria). Obwohl er durch CFDI 4.0 abgelöst wurde, verwenden viele historische Rechnungen noch diese Version. Sie enthält die UUID (folio fiscal), RFC-Kennungen sowie IEPS-/IVA-Steuerberechnungen.

## So verarbeitet DocBits das Format

DocBits hat einen eigenen Formateintrag für diesen Standard (genaue Bezeichnung: `MEXICO CFDI 3.3`). Für Rechnungen stehen Klassifizierung, Transformation, Vorschau und Extraction Paths zur Verfügung. Die [Anleitung Mexiko](mexico.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Gutschriften: Die Regelliste enthält für dieses Format keinen eigenen Gutschrifteintrag. Eine Transformation kann eine Gutschrift über die Rechnungszuordnung klassifizieren. Testen Sie daher eine repräsentative Gutschrift, bevor Sie sich darauf verlassen.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/mexico-cfdi-3-3-preview.png" alt="Mexico-CFDI-3.3-Rechnungsvorschau in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine mexikanische CFDI-3.3-Rechnung</p></figcaption></figure>

## Verwandte Seiten

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Mexiko](mexico.md)
