---
description: "Infor-CSD-Rechnungen über ION-BODs anbinden und prüfen; vom Zurückschreiben von Lieferantenstammdaten unterscheiden."
---

# Infor-CSD-Integration

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-de.png" alt="Schema für Stammdaten nach DocBits, Rechnungen nach LN oder CSD und die gesonderte Schnittstelle des Lieferantenportals."><figcaption><p>Allgemeine Übersicht. Die vereinbarte Schnittstelle und das fachliche Ergebnis müssen für die jeweilige Umgebung geprüft werden.</p></figcaption></figure>

Infor CSD steht für **Infor CloudSuite Distribution**. Die Infor-Dokumentation verwendet auch **Distribution SX.e**. Diese Anleitung gilt, wenn für die Anbindung zwischen DocBits und CSD Infor-ION-BODs vereinbart sind.

DocBits stellt ION/BOD-Exportkonfigurationen bereit. Die Transformation und die empfangende CSD-Konfiguration bestimmen, wie aus der Nachricht eine Lieferantenrechnung wird. In den hier beschriebenen Exportarten gibt es keine gesonderte CSD-Auswahl. Wählen Sie nicht M3 oder LN, nur weil CSD ebenfalls ein Infor-ERP ist.

## Datenflüsse

| Richtung | Zweck |
| --- | --- |
| CSD → DocBits | Vorhandene Lieferanten, Bestellungen und benötigte Wareneingänge für Prüfung und Abgleich importieren. |
| DocBits → ION → CSD | Geprüfte Rechnungsdaten durch die freigegebene BOD-Transformation an CSD senden. |
| DocBits → IDM | Dokument und konfigurierte Metadaten ablegen, wenn IDM Teil der Lösung ist. |
| Lieferantenportal → CSD | Einen Lieferantenstammsatz anlegen oder ändern. Dafür ist eine eigene Schnittstelle erforderlich; siehe [Lieferantenportal und Infor CSD](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-csd.md). |

## Voraussetzungen

Klären Sie mit dem Integrationsadministrator:

* CSD-Mandant und Gesellschaft, DocBits-Organisation/Unterorganisation und Testumgebung.
* Vorhandene Lieferantenkennungen und den ersten Stammdatenimport nach DocBits. Die empfangende Schnittstelle beschreibt der [Lieferanten-BOD-Import](../../importing-customer-master-data/importing-via-the-api/supplier-bod.md). Prüfen Sie den tatsächlich von CSD veröffentlichten BOD und dessen Feldzuordnung vor der Aktivierung.
* DocBits-BOD-Mapping, ION-Transformation, Verbindungspunkte und die von CSD angenommene Rechnungsnachricht. Ein `CaptureDocument` ist nicht automatisch ein CSD-`SupplierInvoice`; die Transformation muss vereinbart und eingerichtet sein.
* Ob IDM verwendet wird und wie Dokumentmetadaten zum ERP-Datensatz verknüpft werden.
* Die Überwachung von Bestätigungen und Ablehnungen. Ein HTTP-Erfolg beim ION-Transport belegt noch keine fachliche Annahme durch CSD.

## ION/BOD-Export einrichten

1. Bereiten Sie den [ION-API-Endpunkt](../creating-an-ion-api-endpoint.md), die mandantenspezifischen [ION-API-Zugangsdaten](../creating-an-ion-api-file.md) und das freigegebene [BOD-Mapping](../creating-a-bod-mapping-file.md) vor.
2. Konfigurieren Sie in ION den vereinbarten Fluss vom DocBits-Verbindungspunkt über die CSD-spezifische Transformation zum CSD-Empfänger. Prüfen Sie die genauen BOD-Namen für Ein- und Ausgang sowie die Zielgesellschaft.
3. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Export** in der vorgesehenen DocBits-Organisation. Legen Sie die Konfiguration für **Rechnung** und die benötigte Unterorganisation an oder bearbeiten Sie sie.
4. Verwenden Sie **Infor ION** für den BOD-Weg oder **Infor IDM + ION BOD**, wenn IDM zur vereinbarten Lösung gehört. Hinterlegen Sie ION-API-Zugangsdaten und BOD-Mapping; das IDM-Mapping nur für den IDM-Weg. Siehe [Exporteinstellungen](../../../administration-and-setup/settings/document-processing/export/README.md).
5. Prüfen und speichern Sie die Konfiguration. Aktivieren Sie den freigegebenen ION-Fluss nach Prüfung der Ziele und Mappings.
6. Exportieren Sie eine Testrechnung für einen vorhandenen Lieferanten außerhalb der Produktion. Prüfen Sie DocBits-Ergebnis, ION-Verarbeitung, gegebenenfalls IDM-Dokument und die in CSD **Vendor Invoice Center Entry** angelegte Rechnung.

Verwenden Sie das für das Projekt freigegebene CSD-Mapping. M3-MI-Mappings und LN-`ExternalInvoiceRegistration`-Mappings gehören zu anderen Schnittstellen.

## Kostenrechnungen ohne Bestellung

CSD bietet beim Lieferanten **Allow Invoices Without Purchase Orders** unter **Vendor Setup → eCommerce → Process Invoice Settings**. Ist die Option aus, kann eine Rechnung ohne Bestellung abgelehnt werden, ohne einen Datensatz in Vendor Invoice Center Entry anzulegen. Hat der Lieferant Ship-from-Datensätze, gilt die entsprechende Einstellung des Ship-from-Datensatzes. Stimmen Sie den vorgesehenen Prozess vor einer Änderung mit dem CSD-Administrator ab. Siehe [Infor-Feldbeschreibung](https://docs.infor.com/csdis/latest/en-us/useradminlib_csd_cloud/sxepgov/tfq1503926051241.html).

Prüfen Sie bei einer fehlenden oder ungültigen Bestellnummer auf einer Kostenrechnung diese Einstellung und den gemappten Rechnungstyp. Prüfen Sie auch die vom vereinbarten CSD-Mapping benötigten Konten und Dimensionen.

## Abnahme

Testen Sie eine Bestellrechnung und, falls benötigt, eine Kostenrechnung ohne Bestellung. Vergleichen Sie Lieferant, Gesellschaft, Rechnungsnummer, Währung, Beträge und Steuern in DocBits und CSD. Prüfen Sie Bestell- und Wareneingangsreferenzen sowie den fachlichen Empfang und den Fehlerweg. Halten Sie Kennungen und Ergebnisse vor einer Wiederholung fest, um doppelte Rechnungen zu vermeiden.

Verwenden Sie die [Checkliste für LN- und CSD-Integrationen](../integration-checklist.md) für Mapping-Prüfung, Abnahmeszenarien und Fehlerdiagnose.

## Abgrenzung zum Lieferantenportal

Eine CSD-Rechnungsanbindung stellt nicht automatisch das Anlegen oder Ändern von Lieferanten über das Portal bereit. Die M3-Standardvorlage ruft M3-MI-Programme auf. Für CSD sind Zieloperation, Mapping, Freigabeauslöser und Ergebnisverarbeitung gesondert festzulegen. Siehe [Lieferantenportal und Infor CSD](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-csd.md).

Diese Anleitung dokumentiert den ION/BOD-Einrichtungsweg. Sie bestätigt weder das Mapping noch die Bereitstellung oder einen erfolgreichen Export in einem bestimmten Kundenmandanten.

[Export-Mappings für Infor LN und CSD](../export-mapping-for-ln-and-csd.md)
