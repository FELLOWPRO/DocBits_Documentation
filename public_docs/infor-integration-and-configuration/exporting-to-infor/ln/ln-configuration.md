# LN-Konfiguration

Richten Sie die für Ihre LN-Umgebung vereinbarte Rechnungsschnittstelle ein. Die folgenden Wege verwenden unterschiedliche Mappings. Wählen Sie den Weg, bevor Sie Dateien vorbereiten oder einen ION-Flow aufbauen.

| Weg | DocBits-Auswahl | Benötigte Konfiguration |
| --- | --- | --- |
| LN-Rechnungs-API | **Infor IDM + LN** | ION-API-Zugangsdaten, IDM-Mapping und LN-Mapping für `ExternalInvoiceRegistration`. |
| ION/BOD | **Infor ION** oder **Infor IDM + ION BOD**, wenn IDM enthalten ist | ION-API-Zugangsdaten, freigegebenes BOD-Mapping, ION-Connection-Points und Transformationen; IDM-Mapping beim IDM-Weg. |

Der Weg über die LN-Rechnungs-API benötigt die unten beschriebene BOD-Transformationskette nicht. Ein erfolgreicher ION-Transport und eine IDM-Ablage sind vom fachlichen Ergebnis in LN getrennt zu prüfen.

## Umgebung und Dateien vorbereiten

Bestätigen Sie mit der Integrationsadministration:

* Testumgebung, finanzielle/logistische LN-Firmen und DocBits-Organisation/Suborganisation.
* Lieferantenkennung der Rechnung sowie benötigte Konten, Dimensionen, Steuercodes und Bestell-/Wareneingangsreferenzen.
* [ION-API-Endpunkt](../creating-an-ion-api-endpoint.md) und [ION-API-Zugangsdaten](../creating-an-ion-api-file.md) für diese Umgebung.
* Freigegebene Mapping-Dateien des gewählten Wegs und deren Versionsstände.
* Empfangende LN-Operation und Prüfung von Rechnungsergebnis oder Ablehnung.

Verwenden Sie die `.ionapi`-Datei ausschließlich im autorisierten Konfigurationsprozess. Sie enthält Zugangsdaten und gehört nicht in allgemein geteilte Beispiele, Screenshots oder Git.

## ION/BOD-Flow einrichten

Dieser Abschnitt gilt für den BOD-Weg. Navigation und verfügbare Aktionen können je nach Infor-OS-Version und Berechtigungen abweichen.

1. Importieren und genehmigen Sie unter **ION Desk → Connect → Mappings** das vereinbarte Transformationspaket.
2. Erstellen oder wählen Sie unter **Connection Points** den DocBits-Connection-Point vom Typ **IMS via API Gateway**. Verwenden Sie Logical ID und Client-Informationen der vorgesehenen Umgebung. Wo eine **ION API Client Id** erforderlich ist, verwenden Sie den Wert `ci` aus der autorisierten `.ionapi`-Datei.
3. Konfigurieren Sie auf der Registerkarte **Documents** das für DocBits vereinbarte ausgehende Dokument. Der hier beschriebene `Sync.CaptureDocument`-Flow benötigt dieses Dokument am sendenden Connection Point.
4. Erstellen Sie unter **Data Flows** einen **Document Flow** aus DocBits-Quelle, freigegebenen Transformationen und LN-Connection-Point für die richtige Firma.
5. Prüfen Sie Eingangs-/Ausgangsdokumente aller Mappings und die empfangende Subscription. Ein dokumentierter Aufbau transformiert `Sync.CaptureDocument` in `Load.SupplierInvoice` und anschließend in `Process.SupplierInvoice`. Verwenden Sie das tatsächlich freigegebene Paket; Mapping-Namen und Zwischendokumente sind keine allgemeingültigen Standardwerte.
6. Wenn der Aufbau `Acknowledge.SupplierInvoice` zurückliefert, konfigurieren Sie dessen Weg zum vorgesehenen DocBits-Empfänger und prüfen Sie die Zuordnung zum Exportversuch. Ein aktiver Ausgangsflow belegt keinen vorhandenen Rückkanal.
7. Prüfen Sie Ziele, Mappings und Dokument-Subscriptions mit der Infor-Administration und aktivieren Sie danach den vorgesehenen Testflow.

Die [Infor-ION-Übersicht](https://docs.infor.com/ln/10.8/en-us/lnesolh/lnoshybridng/wxa1699288671147.html) erklärt Connection Points und Dokumentflüsse. Nutzen Sie die für Ihre Umgebung geltende Version.

## Export in DocBits konfigurieren

1. Öffnen Sie in der vorgesehenen Organisation **Einstellungen → Dokumentverarbeitung → Export** und wählen Sie **Neu**, oder öffnen Sie die zu pflegende Konfiguration.
2. Tragen Sie einen **Konfigurationstitel** ein, wählen Sie den **Dokumenttyp** und gegebenenfalls die laut Routing benötigte **Suborganisation**.
3. Wählen Sie **Infor** und den **Infor-Typ** für den Weg aus der obigen Tabelle.
4. Hinterlegen Sie ION-API-Zugangsdaten und Mapping-Dateien dieses Wegs. Bei **Infor IDM + LN** benötigt das Formular **ION-API-Datei**, **IDM-Mapping-Datei** und **LN-Mapping-Datei**. Beim BOD-Weg verwenden Sie das freigegebene BOD-Mapping und ergänzen das IDM-Mapping nur bei einer Auswahl mit IDM.
5. Prüfen Sie Zielumgebung, Firmenwerte und Geltungsbereich vor dem Speichern.

Die gemeinsamen Felder beschreibt die Seite [Exporteinstellungen](../../../administration-and-setup/settings/document-processing/export/README.md).

## LN-API-Mapping prüfen

Das [LN-Mapping-Beispiel](example-export-ln/README.md) beschreibt Kopf-, Steuer-, Wareneingangs- und Kostenfelder der Rechnungs-API. Stimmen Sie die tatsächlich erforderlichen Felder mit dem empfangenden LN-Service ab.

Der folgende Auszug veranschaulicht vorhandene Mapping-Konventionen. Er ist unvollständig und keine hochladbare Konfiguration. Ersetzen Sie den Platzhalter durch die freigegebene Firma.

```properties
StaticFields=FinancialCompany
SF_FinancialCompany=<FINANCIAL_COMPANY>
HeaderFields=SupplierCode,InvoiceNumberSupplier,InvoiceDate,InvoiceCurrency
HF_SupplierCode=supplier_id
HF_InvoiceNumberSupplier=invoice_id
HF_InvoiceDate=invoice_date
HF_InvoiceCurrency=currency
```

Damit ein in DocBits angezeigtes Feld LN erreicht, muss es auch im jeweiligen Exportmapping enthalten sein. Prüfen Sie Steuerland, Steuercode, Bemessungsgrundlage und Steuerbetrag in den ausgehenden Steuerzeilen; siehe [Steuercodes nach LN exportieren](export-tax-codes-to-ln.md).

## Vor dem Produktivstart verifizieren

Führen Sie die [Checkliste für LN- und CSD-Integrationen](../integration-checklist.md) mit autorisierten Nichtproduktionsrechnungen durch. Prüfen Sie DocBits, gegebenenfalls ION und IDM sowie den empfangenden LN-Datensatz oder die Ablehnung. Bewahren Sie Mapping-Version und Testergebnis in den Implementierungsunterlagen auf.

Diese Rechnungskonfiguration legt keine Lieferanten/Geschäftspartner aus Portalregistrierungen an. Diese gesonderte Anforderung beschreibt [Supplier Portal und Infor LN](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md).

**Wie prüfe ich die LN-Konfiguration?** · [Infor und Export](../../../practice/50-cases.md#set-7)
