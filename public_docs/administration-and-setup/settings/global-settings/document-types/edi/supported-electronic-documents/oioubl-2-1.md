---
description: OIOUBL 2.1 elektronische Dokumentenunterstützung in DocBits
---

# 🇩🇰 OIOUBL 2.1

Verwenden Sie diese Seite, wenn dänische Lieferanten OIOUBL-2.1-Dateien senden. DocBits liest das UBL-XML und verwendet es für die Vorschau und die Rechnungsfelder.

{% hint style="info" %}
OIOUBL und [Peppol BIS](peppol-bis-3-0.md) sind getrennte Profile. Die UBL-Syntax allein zeigt nicht, dass eine Datei OIOUBL ist. Prüfen Sie daher die Profilkennung in der Datei.
{% endhint %}

| Eigenschaft          | Wert                                      |
| -------------------- | ----------------------------------------- |
| **Land / Region**    | Dänemark                                  |
| **Dokumenttypen**    | Rechnung, Gutschrift, Mahnung, Kontoauszug |
| **Format**           | UBL 2.1 XML                               |
| **Standard**         | OIOUBL 2.1                                |

OIOUBL 2.1 ist die aktuelle Version des dänischen E-Rechnungsstandards. Er basiert auf OASIS UBL 2.1 und erweitert den internationalen Standard um dänische Geschäftsregeln und Codelisten, die vom dänischen öffentlichen Sektor gefordert werden.

## So verarbeitet DocBits das Format

DocBits hat einen eigenen Formateintrag für diesen Standard (genaue Bezeichnung: `OIOUBL 2.1`). Für Rechnungen stehen Klassifizierung, Transformation, Vorschau und Extraction Paths zur Verfügung. Die [Anleitung Dänemark](denmark.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Gutschriften: Die Regelliste enthält für dieses Format keinen eigenen Gutschrifteintrag. Eine Transformation kann eine Gutschrift über die Rechnungszuordnung klassifizieren. Testen Sie daher eine repräsentative Gutschrift, bevor Sie sich darauf verlassen.
* Mahnung (Reminder) und Kontoauszug (Statement) sind Dokumenttypen des OIOUBL-Standards. Die Regelliste enthält nur einen Eintrag für Rechnungen. Testen Sie diese Dokumenttypen daher, bevor Sie sich darauf verlassen.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/denmark-oioubl-preview.png" alt="OIOUBL-2.1-Rechnungsvorschau in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine dänische OIOUBL-2.1-Rechnung</p></figcaption></figure>

## Verwandte Seiten

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Dänemark](denmark.md)
* [Denmark OIOUBL](denmark-oioubl.md)
