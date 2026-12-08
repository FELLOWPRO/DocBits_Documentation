# Infor-LN-Integration

DocBits kann Lieferanten- und Bestelldaten aus Infor LN importieren und Rechnungsdaten an LN exportieren. Verwenden Sie die für Ihre Umgebung vereinbarte Schnittstelle. Stammdatenimport und Rechnungsexport sind vom Zurückschreiben von Lieferantendaten aus dem Lieferantenportal getrennt.

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-de.png" alt="Schema für Stammdaten nach DocBits, Rechnungen nach LN oder CSD und die gesonderte Schnittstelle des Lieferantenportals."><figcaption><p>Allgemeine Übersicht. Die vereinbarte Schnittstelle und das fachliche Ergebnis müssen für die jeweilige Umgebung geprüft werden.</p></figcaption></figure>

## Datenflüsse

| Richtung | Zweck | Anleitung |
| --- | --- | --- |
| LN → DocBits | Vorhandene Lieferanten und Bestellungen für Erkennung und Abgleich bereitstellen. Wareneingänge einbeziehen, wenn Ihr Prozess sie benötigt. | [Lieferanten und Bestellungen aus Infor LN](../../importing-customer-master-data/ln/suppliers-and-purchase-orders/README.md) |
| DocBits → LN-Rechnungs-API | Rechnungen mit den erforderlichen Kopf-, Steuer-, Kosten- und Wareneingangszeilen registrieren. | [LN-Mappingbeispiel](example-export-ln/README.md) |
| DocBits → ION → LN | Einen BOD durch die freigegebene ION-Transformation und den Dokumentenfluss senden. | [LN-Konfiguration](ln-configuration.md) und [BOD-Mapping](../creating-a-bod-mapping-file.md) |
| Lieferantenportal → LN | Einen Lieferanten/Geschäftspartner nur über eine gesondert vereinbarte und abgenommene Schnittstelle anlegen oder ändern. | [Lieferantenportal und Infor LN](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md) |

## Voraussetzungen

Klären Sie LN-Umgebung, finanzielle und logistische Gesellschaft, DocBits-Organisation und Unterorganisation sowie den vorgesehenen Weg: LN-Rechnungs-API oder ION/BOD. Die mandantenspezifischen ION-API-Zugangsdaten und freigegebenen Mappingdateien erhalten Sie vom Integrationsadministrator.

Der Rechnungslieferant muss bereits in LN existieren. Seine Kennung muss zum importierten Lieferanten in DocBits passen. Prüfen Sie Gesellschaft, Währung, Steuercodes, Sachkonten und Dimensionen. Bei Bestellrechnungen sind außerdem Bestellung, Position und Wareneingangsreferenzen erforderlich.

## Rechnungsexport konfigurieren

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Export**. Legen Sie die Konfiguration für den vorgesehenen Dokumenttyp und die Unterorganisation an oder bearbeiten Sie sie.
2. Wählen Sie für die LN-Rechnungs-API **Infor IDM + LN** und hinterlegen Sie die ION-API-Zugangsdaten sowie das IDM- und LN-Mapping der Zielumgebung. Siehe [LN-Mappingbeispiel](example-export-ln/README.md).
3. Verwenden Sie für den vereinbarten ION/BOD-Weg **Infor ION** oder **Infor IDM + ION BOD** mit dem freigegebenen BOD-Mapping. Richten Sie den empfangenden LN-Verbindungspunkt und die Transformation in ION ein; siehe [LN-Konfiguration](ln-configuration.md).
4. Prüfen Sie die Konfiguration vor dem Speichern. Ein LN-API-Mapping und ein BOD-Mapping gehören zu unterschiedlichen Schnittstellen.
5. Testen Sie den vereinbarten Weg mit einer Rechnung außerhalb der Produktion. Prüfen Sie das Ergebnis in DocBits, gegebenenfalls ION und IDM sowie in LN.

Die LN-Rechnungs-API verwendet `ExternalInvoiceRegistration`. Das [Mappingbeispiel](example-export-ln/README.md) beschreibt Kopf-, Steuer-, Wareneingangs- und Kostenfelder. Ersetzen Sie die dortigen Beispielgesellschaften durch Ihre Werte.

## Ergebnis prüfen und Fehler eingrenzen

Notieren Sie Rechnungsnummer, Lieferantennummer, Zielgesellschaft und Korrelationskennung. Prüfen Sie das Exportergebnis in DocBits und das fachliche Ergebnis in LN. Verfolgen Sie bei BODs auch Bestätigungen oder Ablehnungen in ION. Prüfen Sie bei IDM, ob das gespeicherte Dokument vom vorgesehenen Datensatz aus geöffnet werden kann.

Fehlt die Rechnung, prüfen Sie Organisation, Exportkonfiguration, Authentifizierung, Gesellschaftswerte, Mapping und empfangenden Dienst beziehungsweise ION-Fluss vor einem erneuten Export. Für HTTP 500 hilft die [LN-Exportfehler-Anleitung](../../../overview-and-basics/faq/infor-ln-ln-integration/export-error-error-exporting-document-to-ln.-status-code-500/README.md); für Steuern die [Steuercode-Anleitung](export-tax-codes-to-ln.md).

Verwenden Sie die [Checkliste für LN- und CSD-Integrationen](../integration-checklist.md) für Mapping-Prüfung, Abnahmeszenarien und Fehlerdiagnose.

## Abgrenzung zum Lieferantenportal

Ein Rechnungsexport legt keinen Lieferanten oder Geschäftspartner an. Die M3-Vorlage des Lieferantenportals verwendet M3-MI-Programme wie `CRS620MI`. Eine andere URL macht daraus keine LN-Lieferantenschnittstelle. Die gesonderten Anforderungen beschreibt [Lieferantenportal und Infor LN](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md).

Eine gespeicherte Konfiguration belegt noch keinen erfolgreichen Transfer in Ihrem Mandanten. Halten Sie das Testergebnis vor dem Produktivstart fest.

[Export-Mappings für Infor LN und CSD](../export-mapping-for-ln-and-csd.md)
