---
description: "Lieferantendaten und Rechnungsexport mit Infor LN einordnen und Anforderungen an das Zurückschreiben aus dem Portal festlegen."
---

# Lieferantenportal und Infor LN

DocBits unterstützt die [Infor-LN-Rechnungsanbindung](../../../infor-integration-and-configuration/exporting-to-infor/ln/README.md) und den [Import vorhandener LN-Lieferanten](../../../infor-integration-and-configuration/importing-customer-master-data/ln/suppliers-and-purchase-orders/README.md). Diese Datenflüsse legen bei einer Portalregistrierung keinen Lieferanten/Geschäftspartner in LN an und ändern ihn auch nicht.

## Welchen Lieferantenprozess benötigen Sie?

| Anforderung | Konfiguration |
| --- | --- |
| Einen Lieferanten auf einer Rechnung erkennen und beim Abgleich verwenden. | Vorhandene LN-Lieferantenstammdaten nach DocBits importieren. |
| Eine Rechnung mit vorhandener Lieferantennummer an LN senden. | LN-Rechnungs-API oder freigegebenen ION/BOD-Export unter **Einstellungen → Dokumentenverarbeitung → Export** konfigurieren. |
| Einen Lieferanten/Geschäftspartner anlegen oder geänderte Portaldaten nach LN zurückschreiben. | Eine gesonderte Schnittstelle für das Lieferantenportal vereinbaren und abnehmen. |

## Umfang der Standardkonfiguration

Die [M3-Exportkonfiguration](export-configuration-for-supplier-portal-for-m3.md) verwendet M3-MI-Programme wie `CRS620MI` und M3-Transaktionen zum Anlegen und Ändern. URL-Felder und editierbares JSON machen diese Vorlage nicht zu einem LN-Lieferantenkonnektor. Übernehmen Sie Programme, Aktionen und Feldnamen nicht unverändert nach LN.

Die hier beschriebene Standardkonfiguration belegt kein fertig eingerichtetes LN-Mapping zum Anlegen oder Ändern von Lieferanten. Ein LN-Rechnungsexport ersetzt es nicht. Prüfen Sie eine projektspezifische Lieferantenschnittstelle mit dem Integrationsteam vor der Aktivierung.

## Zurückschreiben nach LN festlegen

Dokumentieren und genehmigen Sie:

1. Zielgesellschaft und unterstützte LN-Operationen zum Anlegen und Ändern von Lieferanten/Geschäftspartnern.
2. Den Portal-Freigabestatus, der den Aufruf auslöst, sowie den Umgang mit späteren Änderungen.
3. Die benötigten Kennungs-, Namens-, Adress-, Kontakt-, Steuer- und Zahlungsfelder. Legen Sie das führende System für jede Kennung fest.
4. Regeln für Neuanlage, Änderung, Pflichtfelder und Dubletten.
5. Die zurückgegebene LN-Kennung, ihre Speicherung in DocBits und den Abgleich beim regulären Lieferantenimport.
6. Fehleranzeige und Auswirkung eines fehlgeschlagenen Schreibvorgangs auf die Portal-Freigabe.

Prüfen Sie mit einem Testlieferanten außerhalb der Produktion Neuanlage, spätere Änderung und Ablehnung. Vergleichen Sie den LN-Geschäftspartner und den DocBits-Lieferanten. Halten Sie freigegebenes Mapping und Ergebnisse vor dem Produktivstart fest.

Solange diese Schnittstelle nicht festgelegt ist, pflegen Sie den Lieferanten in LN und importieren ihn nach DocBits. Beschreiben Sie diesen Ablauf für Portaladministratoren; ein Rechnungsexport ist keine Lieferantenanlage.
