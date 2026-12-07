---
description: "Ermitteln Sie die konfigurierte eDocs-Familie, Syntax, Version und das Profil, bevor Sie die Dokumentverarbeitung testen."
---

# eDocs-Formate, Versionen und Länderanleitungen

Elektronische Rechnungen treffen in vielen Formaten ein. Diese Seite und die Länderanleitungen helfen Ihnen herauszufinden, ob DocBits für das Format, das Sie erhalten, eine Konfiguration hat, welche Versionen verfügbar sind und wo Sie sie in den Einstellungen finden. Beginnen Sie mit dem Quelldokument und der passenden Länderanleitung. Ein Ländername allein bezeichnet kein Dateiformat.

{% hint style="info" %}
Die Anleitungen beschreiben die verfügbaren Regeln und Konfigurationskomponenten, nicht eine Zertifizierung jeder Datei, jeder gesetzlichen Anforderung oder jeder Einführung in Produktion. Ihre Organisation kann die Standardwerte überschreiben.
{% endhint %}

## Die Unterstützungsmatrix richtig lesen

Ein Format hat vier voneinander unabhängige Eigenschaften. Beispiele:

* **Familie:** das elektronische Dokumentformat, zum Beispiel XRechnung, Factur-X, KSeF oder CFDI.
* **Syntax:** der tatsächliche Dateninhalt, zum Beispiel CII-XML, UBL-XML oder ein PDF mit eingebettetem XML. Ein PDF-Scan, JSON-Export oder QR-Bild ist kein gleichwertiger XML-Dateninhalt.
* **Version:** die angegebene Veröffentlichung oder Schemaversion, zum Beispiel 3.0.2 für XRechnung. Eine generische Familienbezeichnung belegt nicht die Unterstützung jeder Version.
* **Profil:** eine geschäftliche oder datenbezogene Teilmenge, zum Beispiel BASIC, EN16931, EXTENDED oder Selbstfakturierung. Ein Profil ist keine Veröffentlichungsversion.

Jedes Format in den Länderanleitungen wird mit seinen **Komponenten** gezeigt. Jede Komponente ist ein eigener Konfigurationsschritt:

| Komponente | Aufgabe |
| --- | --- |
| Erkennung | DocBits identifiziert die Datei als dieses Format und Geschäftsdokument. |
| Transformation | Wandelt das Quell-XML in einen strukturierten XML-Baum um. |
| Preview | Definiert die lesbare Ansicht des Dokuments. |
| Extraction Paths | Füllt DocBits-Felder und Tabellenspalten aus dem transformierten XML. |

Ein konfiguriertes Profil hat nicht zwangsläufig eine eigene Erkennungsregel. Der in einer Länderanleitung angezeigte Dokumenttyp ist der Typ, unter dem die Konfiguration gesucht wird; eine Transformation kann eine Gutschrift dennoch über eine Rechnungszuordnung klassifizieren, testen Sie daher eine Gutschrift und prüfen Sie den gespeicherten Typ. Auch das Darstellen oder Extrahieren einer Datei bestätigt für sich allein nicht alle gesetzlichen Regeln, Signaturen, steuerlichen Freigaben oder die Netzwerkzustellung.

## Wichtige Hinweise

* Katalogeinträge beschreiben die verfügbare Konfiguration. Prüfen Sie die in Ihrer Organisation wirksamen Regeln und testen Sie repräsentative Quelldateien, bevor Sie sich auf ein Format verlassen.
* Dateiverarbeitung, gesetzliche Validierung und Netzwerkübertragung erfordern getrennte Prüfungen.
* **Chorus Pro** ist eine Übertragungsplattform. Die Verarbeitung von Factur-X- oder Peppol-XML begründet weder eine Verbindung zu Chorus Pro noch eine steuerliche Freigabe. Klären Sie den erforderlichen Connector, die Umgebung und den Übertragungsprozess separat.
* Bewahren Sie bei einer zusätzlichen Anforderung ein Originalbeispiel auf und bestimmen Sie dessen Format, Syntax, Version, Profil und Geschäftsdokumenttyp. Vergleichen Sie es mit der Länderanleitung und testen Sie dann die erforderliche Extraktion und den Export in Ihrer Organisation.
* Versionshinweise: [ZUGFeRD 2.5](zugferd-2-5.md), [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md).

## Länderanleitungen

Die Tabelle verlinkt die Anleitung jedes Landes bzw. jeder Region und eine internationale Anleitung. Jede Anleitung nennt die genauen Formatbezeichnungen, wie sie in DocBits erscheinen, die Dokumenttypen und die verfügbaren Komponenten.

| Land / Region | Familien und Versionsumfang |
| --- | --- |
| [Österreich](austria.md) | Für ebInterface 4.3, 5.0, 6.0 und 6.1 gibt es separate Einträge. |
| [Dänemark](denmark.md) | OIOUBL 2.1 ist der namentlich aufgeführte dänische Eintrag. |
| [Finnland](finland.md) | Für Finvoice 1.3, 2.0, 2.01 und 3.0 gibt es separate Einträge. TEAPPSXML ist eine weitere Familie. |
| [Frankreich](france.md) | Für Factur-X gibt es generische und veröffentlichungsspezifische Einträge, darunter 1.0.05, 1.08 und 1.09. VRBL FR CIUS 1.0 ist separat. |
| [Deutschland](germany.md) | XRechnung hat dreizehn Versionsbezeichnungen von 1.0 bis 3.0.2, jeweils in CII und UBL. ZUGFeRD umfasst ältere Profile sowie Einträge für 2.5 in CII und UBL. |
| [Italien](italy.md) | FatturaPA ist die konfigurierte italienische Familie. |
| [Niederlande](netherlands.md) | Für SI-UBL 2.0 gibt es einen eigenen Eintrag. |
| [Norwegen](norway.md) | EHF Invoice 3.0 ist neben EHF Order, Order Response und Despatch Advice aufgeführt. |
| [Polen](poland.md) | Für KSeF gibt es generische Einträge sowie Einträge für FA2 und FA3. |
| [Slowenien](slovenia.md) | Für e-SLOG 1.6 und 2.0 gibt es separate Einträge. |
| [Spanien](spain.md) | Für Facturae gibt es generische Einträge sowie Einträge für 3.2, 3.2.1 und 3.2.2. |
| [Schweden](sweden.md) | Svefaktura 1.0 ist der namentlich aufgeführte schwedische Eintrag. |
| [Australien](australia.md) | PINT A-NZ hat Regeleinträge für Rechnungen und Gutschriften, die gemeinsam mit Neuseeland verwendet werden. |
| [Neuseeland](new-zealand.md) | PINT A-NZ hat Regeleinträge für Rechnungen und Gutschriften, die gemeinsam mit Australien verwendet werden. |
| [Indien](india.md) | Für India GST E-Invoice und GST CreditNote gibt es separate Einträge. |
| [Indonesien](indonesia.md) | Indonesia E-Faktur ist die konfigurierte Familie. |
| [China](china.md) | Der Katalog enthält Fapiao, E-Fapiao, General VAT Invoice und Special VAT Invoice. |
| [Japan](japan.md) | JP PINT und JP PINT Self-Billing sind separate Einträge. |
| [Südkorea](korea.md) | Korea E-Tax Invoice und Korea NTS sind konfigurierte Familien. |
| [Malaysia](malaysia.md) | Für MyInvois gibt es Regeleinträge für Rechnungen und Gutschriften. |
| [Philippinen](philippines.md) | Philippines EIS ist die konfigurierte Familie. |
| [Singapur](singapore.md) | Für InvoiceNow gibt es Rechnungs- und Gutschrifteinträge. InvoiceNow SG ist eine weitere konfigurierte Bezeichnung. |
| [Taiwan](taiwan.md) | Taiwan eGUI ist die konfigurierte Familie. |
| [Thailand](thailand.md) | Thailand E-Tax Invoice ist die konfigurierte Familie. |
| [Vietnam](vietnam.md) | Vietnam E-Invoice ist die konfigurierte Familie. |
| [Argentinien](argentina.md) | Argentina AFIP und Factura Electronica sind konfigurierte Bezeichnungen. |
| [Brasilien](brazil.md) | Für Brasilien gibt es Einträge für NF-e, NFC-e, CT-e, NFS-e und SPED NFS-e. NFS-e umfasst die Versionen 1.00 und 2.00 bis 2.04, SPED die Versionen 1.00.02 und 1.01. |
| [Chile](chile.md) | Für Chile DTE gibt es Einträge für Rechnungen, Gutschriften und Versandbegleitdokumente. |
| [Kolumbien](colombia.md) | Für Colombia Factura Electronica und Documento Soporte gibt es separate Einträge. |
| Costa Rica | Derzeit ist kein Costa-Rica-spezifischer Formateintrag konfiguriert. Die aktuelle integrierte Verarbeitung ist nicht bestätigt: Lassen Sie den eingesetzten Mapping-Stand vom Support prüfen und testen Sie vor dem Rollout eine repräsentative Quelldatei. |
| [Ecuador](ecuador.md) | Für Ecuador SRI gibt es generische Einträge sowie Einträge für 1.0.0, 1.1.0, 2.0.0 und 2.1.0. Quellensteuer ist ein separater Dokumenttyp. |
| [Mexiko](mexico.md) | Für Mexico CFDI 3.3 und 4.0 gibt es separate Einträge. |
| [Paraguay](paraguay.md) | Paraguay DTE, SIFEN und SIFEN 150 sind konfigurierte Bezeichnungen. |
| [Peru](peru.md) | Für Peru CPE gibt es generische Einträge sowie Einträge für UBL 2.0 und UBL 2.1. Factura Electronica ist eine weitere Bezeichnung. |
| [Uruguay](uruguay.md) | Für Uruguay CFE gibt es generische Einträge sowie Einträge für 24 und 25. E-Factura und E-Nota Credito sind ebenfalls aufgeführt. |
| [Kasachstan](kazakhstan.md) | Kazakhstan ESF ist die konfigurierte Familie. |
| [Saudi-Arabien](saudi-arabia.md) | Für ZATCA Fatoorah, Reporting, Simplified und Tax Invoice gibt es separate Einträge. |
| [Türkei](turkey.md) | Turkey E-Fatura und E-Arsiv sind separate konfigurierte Familien. |
| [Vereinigte Arabische Emirate](united-arab-emirates.md) | UAE VAT Invoice ist die konfigurierte Bezeichnung. |
| [International](international.md) | Internationale Einträge umfassen Peppol BIS 3.0, UBL 2.1, reines CII, EDI, INVOIC02, cXML, OCI, BOD und SPS Commerce RSX 7.7.4. |

## Factur-X / ZUGFeRD: keine Veröffentlichungsversion erfinden

Eine harmonisierte CII Guideline ID kann eine Familie und ein Profil identifizieren, obwohl mehrere Veröffentlichungen dieselbe Kennung 1p0 verwenden. Factur-X XMP Version 1.0 ist eine Schemakennung, keine Veröffentlichung wie 1.08 oder 1.09. ZUGFeRD-XMP kann seine Version angeben. Fehlen maßgebliche Metadaten, behalten Sie das generische Familienergebnis bei und klären Sie die ursprüngliche Datei mit dem Absender.

MINIMUM und BASIC WL können Positionsinformationen auslassen, die in nachgelagerten Schritten benötigt werden. BASIC, EN16931/COMFORT und EXTENDED decken unterschiedliche Datenumfänge ab. Ein umfangreicheres Profil kann Felder enthalten, die Ihre Extraktionszuordnung nicht verwendet. Prüfen Sie die erforderlichen Felder anhand tatsächlicher Beispiele.

## Die Komponentenmatrix auf Länderseiten lesen

Jede Länderanleitung listet die genauen Formatbezeichnungen, den Dokumenttyp, für den sie gelten, und welche Konfigurationskomponenten vorhanden sind:

* **C** = Klassifizierung (erkennt die Datei als dieses Format), **T** = Transformation, **P** = Preview, **E** = Extraction Paths.
* Ein Strich bedeutet, dass die Prüfung für genau dieses Format und diesen Dokumenttyp keine eigene Komponente gemeldet hat. Eine gemeinsam genutzte oder eine Ausweichzuordnung ist damit nicht ausgeschlossen. Prüfen Sie die tatsächlich verwendete Zuordnung mit einer repräsentativen Datei, bevor Sie sich darauf verlassen.
* Der Dokumenttyp ist der Suchschlüssel der Regel (zum Beispiel `INVOICE` oder `CREDIT_NOTE`). Er garantiert nicht den endgültig gespeicherten Rechnungstyp: Eine Transformation kann eine Gutschrift über eine `INVOICE`-Zuordnung klassifizieren.

## Ein Format in Ihrer Organisation prüfen

1. Bewahren Sie das ursprüngliche XML oder das PDF mit seinem eingebetteten XML auf. Lesen Sie den Namespace, die Schema- oder Anpassungskennung sowie die angegebene Version und das Profil.
2. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie das zutreffende Geschäftsdokument (zum Beispiel **Rechnung**) und öffnen Sie **E-Doc**. Suchen Sie nach dem genauen elektronischen Dokumentformat aus der Anleitung.
3. Prüfen Sie die tatsächlich verwendete Quelle (Standard oder Benutzerdefiniert) und ihre aktive Konfigurationsversion. Prüfen Sie Transformation, Preview und Extraction Paths. Das Speichern eines Entwurfs aktiviert ihn nicht.
4. Testen Sie repräsentative Quelldateien für jede benötigte Syntax, Version und jeden Geschäftsdokumenttyp. Prüfen Sie wichtige Felder, Beträge, Steuern, die Klassifizierung als Rechnung oder Gutschrift und den ERP-Export.
5. Bestätigen Sie die Validierungsrichtlinie und den Übertragungsweg separat. Erhalten Sie angepasste Zuordnungen und prüfen Sie Freigaben und Exporthistorie, bevor Sie vorhandene Dokumente neu starten.

Zu Gutschriften, die als Rechnungen erscheinen, und zur sicheren Aktivierung einer Änderung siehe [Abnahmeprüfungen](../credit-note-recognized-as-invoice.md).

Wie Sie Formate mit einem KI-Assistenten prüfen oder ändern, steht unter [DocBits mit Claude oder Codex konfigurieren](../../../../../../advanced-functions-and-tools/docbits-mcp/configuration-with-claude-or-codex.md). Dort finden Sie Verbindung, kopierbare Prompts, Vorschauen, versionierte Änderungen, Prüfungen und Rücknahme.
