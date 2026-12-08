---
description: "CSD-Lieferantenimport und Rechnungsexport vom Anlegen oder Ändern eines Lieferanten über das Portal unterscheiden."
---

# Lieferantenportal und Infor CSD

DocBits kann in eine [Infor-CSD-/CloudSuite-Distribution-Rechnungsanbindung](../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md) eingebunden werden. CSD bezeichnet einen Lieferanten als **Vendor**. Der Import von Lieferantendaten nach DocBits und der Rechnungsexport nach CSD sind getrennt vom Anlegen oder Ändern eines CSD-Lieferanten über das Portal.

## Datenrichtung und Zuständigkeit

| Anforderung | Konfiguration |
| --- | --- |
| Einen vorhandenen CSD-Lieferanten bei Erkennung und Abgleich verwenden. | Vereinbarten Stammdatenfluss von CSD nach DocBits einrichten. Die empfangende Schnittstelle beschreibt der [Lieferanten-BOD-Import](../../../infor-integration-and-configuration/importing-customer-master-data/importing-via-the-api/supplier-bod.md). |
| Eine Rechnung für einen vorhandenen Lieferanten nach CSD senden. | Freigegebenen ION/BOD-Rechnungsexport unter **Einstellungen → Dokumentenverarbeitung → Export** konfigurieren. |
| Einen Lieferanten aus der Registrierung anlegen oder seine Daten in CSD ändern. | Eine gesonderte Schnittstelle für das Lieferantenportal festlegen und abnehmen. |

## Warum die M3-Vorlage keine CSD-Konfiguration ist

Der [M3-Portalexport](export-configuration-for-supplier-portal-for-m3.md) ruft M3-MI-Programme wie `CRS620MI` auf. Eine andere URL macht CSD nicht zu einer M3-Schnittstelle. Verwenden Sie weder M3-Transaktionen noch ein LN-Rechnungsmapping für die CSD-Lieferantenanlage.

Infor beschreibt `SupplierPartyMaster`-BOD-Felder zu CSD-Lieferantendatensätzen, beispielsweise im [Supplier-Warranty-Allowance-Leitfaden](https://docs.infor.com/csdis/latest/en-us/useradminlib_csd_cloud/apolh/xad1565619054433.html). Diese ERP-Funktion belegt noch keine konfigurierte DocBits-Portalrückgabe. Vereinbaren Sie Zieloperation, Nachrichtenrichtung und Mapping für das konkrete Projekt.

## Zurückschreiben nach CSD festlegen

Halten Sie vor der Aktivierung fest:

1. CSD-Mandant und Gesellschaft, Zieloperation und Übertragungsweg.
2. Das Portal-Freigabeereignis, das Neuanlage oder Änderung auslöst.
3. Lieferantenkennung und erforderliche Namens-, Adress-, Kontakt-, Steuer- und Zahlungsfelder. Legen Sie fest, welches System die Lieferantennummer vergibt.
4. Behandlung vorhandener Lieferanten, Dubletten und späterer Änderungen.
5. Rückgabe von CSD-Erfolg oder Ablehnung an DocBits und Verhalten der Portal-Freigabe bei Fehlern.
6. Speicherung der CSD-Lieferantennummer und Abgleich beim regulären Import nach DocBits.

Prüfen Sie einen neuen Testlieferanten, eine spätere Änderung und eine Ablehnung außerhalb der Produktion. Vergleichen Sie den tatsächlichen CSD-Lieferanten und den zugehörigen DocBits-Datensatz. Bewahren Sie Mapping und Abnahmeergebnisse auf.

Ist das Zurückschreiben nicht vereinbart, pflegen Sie den Lieferanten in CSD und importieren ihn nach DocBits. Ein erfolgreicher Rechnungsexport belegt keine Lieferantenanlage oder -änderung aus dem Portal.
