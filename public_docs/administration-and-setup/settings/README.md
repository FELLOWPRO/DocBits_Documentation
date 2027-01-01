# Einstellungen

[Einrichtung und Abnahme](../../practice/implementation.md) · [Rechnungsautomatisierung mit DocBits testen](../../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md)

[Infor LN](../../practice/erp-ln.md) · [Infor M3](../../practice/erp-m3.md) · [Infor CSD](../../practice/erp-csd.md) · [SAP](../../practice/erp-sap.md)

Täglich offene Importe und Exporte prüfen. Wöchentlich Fehler nach Quelle und Regel gruppieren. Monatlich Gruppenrechte und Vertretungen kontrollieren. Für jede Änderung Organisation, bisherigen Wert und erwartete Wirkung dokumentieren.

[Was möchten Sie in DocBits tun?](../../practice/README.md) · [Einstellungs-Assistent](settings-assistant/README.md) · [50 Praxisfälle nach Aufgabe](../../practice/50-cases.md)

Brauchen Sie Hilfe bei einer Einstellung? Fragen Sie den [Settings Assistant](settings-assistant/README.md).

## Video-Tutorial: Einstellungsübersicht und Module

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/de.mp4" %}
Einstellungsübersicht und Module in DocBits
{% endembed %}

Das Video zeigt die fünf Gruppen der Einstellungsübersicht, die Suche und die Schnellzugriffe sowie was die drei Modulseiten steuern.

<figure><img src="../../.gitbook/assets/settings-overview-20261208-de.png" alt="Deutsche Einstellungsübersicht mit Suchfeld links und Schnellzugriffen auf Unternehmensinformationen, Benutzer, Dokumenttypen, Import, Export und Integration und SSO"><figcaption><p>Über die Suche links finden Sie Einstellungen. Die Kacheln unter Schnellzugriff führen direkt zu häufig genutzten Seiten.</p></figcaption></figure>

In den **Settings** konfigurieren Administratoren DocBits für ihre Organisation: wer darin arbeiten darf, wie Dokumente importiert, verarbeitet und exportiert werden, welche Nachrichten versendet werden und wie DocBits sich mit anderen Systemen verbindet. Die Einstellungen sind für Administratoren gedacht. Eine Änderung wirkt sich auf laufende Dokumente und andere Benutzer aus, sobald sie gespeichert ist. Probieren Sie neue Konfigurationen deshalb zuerst in einer Testorganisation aus.

## Wo fange ich an?

| Ich möchte ... | Öffnen Sie Settings → | Seite |
|---|---|---|
| Firmenname, Adresse oder rechtliche Kennungen ändern | Organisation & Zugriff → Company Information | [Company Information](global-settings/company-information/README.md) |
| Einen Benutzer hinzufügen oder eine Rolle ändern | Organisation & Zugriff → Users | [Users](global-settings/groups-users-and-permissions/users/README.md) |
| Einschränken, wer welche Dokumente sieht | Organisation & Zugriff → Groups and Permissions | [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md) |
| Der App die Farben meines Unternehmens geben | Organisation & Zugriff → Appearance | [Appearance](appearance.md) |
| Eine neue Art von Dokument einrichten (Felder, Tabellen, Skripte) | Dokumentenverarbeitung → Document Types | [Document Types](global-settings/document-types/README.md) |
| Dokumente per E-Mail, FTP oder Upload empfangen | Dokumentenverarbeitung → Import | [Import](document-processing/import/README.md) |
| Verarbeitete Dokumente an das ERP senden | Dokumentenverarbeitung → Export | [Export](document-processing/export/README.md) |
| Einen API-Schlüssel erhalten oder Single Sign-On einrichten | System und Administration → Integration & SSO | [Integration](global-settings/integration/README.md) |
| Infor ION oder Vertex Tax einrichten | System & Administration → Drittanbieter-Integrationen | [Drittanbieter-Integrationen](third-party-integrations.md) |
| Ändern, wer E-Mail-Benachrichtigungen erhält | Kommunikation & Benachrichtigungen → Email Notification | [Email Notification](global-settings/email-notification/README.md) |

Mit dem Suchfeld oben in der Einstellungsübersicht finden Sie jede Seite über ihren Namen; die Schnellzugriffe führen direkt zu den am häufigsten genutzten Seiten.

## Die fünf Gruppen

Das linke Menü und die Übersicht gruppieren die Seiten nach ihrem Zweck. Einige Seiten haben Unterseiten, zum Beispiel enthält Document Types die Seiten Classification and Extraction und OCR Settings.

## 1. Organisation & Zugriff

Verwalten Sie Ihr Unternehmensprofil und steuern Sie, wer worauf zugreifen darf.

* **Company Information**: Firmenname, Adresse, Steuernummer und weitere rechtliche Kennungen. Siehe [Company Information](global-settings/company-information/README.md).
* **Users**: Benutzerkonten hinzufügen, bearbeiten oder deaktivieren und Rollen zuweisen (Admin, System Admin). Siehe [Users](global-settings/groups-users-and-permissions/users/README.md).
* **Sub-Organizations**: Unterorganisationen für Setups mit mehreren Gesellschaften erstellen und verwalten. Siehe [Sub-Organizations](global-settings/groups-users-and-permissions/sub-organizations/README.md).
* **Groups and Permissions**: Benutzergruppen definieren und detaillierte Berechtigungen für jede Gruppe konfigurieren. Siehe [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md).
* **Subscription Plan**: Ihr Tarif, die enthaltenen Apps und Ihre Nutzung. Siehe [Subscription Plan](global-settings/subscription-plan/README.md).
* **Infrastructure**: die DocBits-Komponenten und die Region, in der Ihre Organisation läuft. Siehe [Infrastructure](infrastructure.md).
* **Appearance**: Farben, Eckenradius, Dichte und Schriftart der Organisation; die gesamte App folgt diesem Theme im hellen und im dunklen Modus. Siehe [Appearance](appearance.md).

## 2. Dokumentenverarbeitung

Konfigurieren Sie, wie Dokumente importiert, verarbeitet und exportiert werden.

* **Documents Expiry**: Regeln für das automatische Löschen von Dokumenten festlegen (zum Beispiel Löschung nach 48 Stunden oder 1 Woche). Siehe [Documents Expiry](document-processing/documents-expiry.md).
* **Document Types**: die Dokumenttypen definieren und konfigurieren, die DocBits verarbeitet (Invoices, Orders, Delivery Notes usw.), einschließlich Felder, Tabellenspalten und Skripte. Siehe [Document Types](global-settings/document-types/README.md).
  * **Classification and Extraction**: Dokumenttrennung, Betragsformatierung, Methoden der Tabellenextraktion, Klassifizierungsregeln und KI-Modelle. Siehe [Classification and Extraction](document-processing/classification-and-extraction/README.md).
  * **OCR Settings**: Qualitätsschwellenwerte der OCR, Nutzung von E-Text, AI-OCR-Version und Verhalten der Tabellenextraktion. Siehe [OCR Settings](document-processing/ocr-settings.md).
* **Import**: wie Dokumente in DocBits gelangen, per E-Mail (IMAP/Office 365), FTP oder Datei-Upload, einschließlich Dateitypen und Seitenlimits. Siehe [Import](document-processing/import/README.md).
* **Lookup Master Data**: wie extrahierte Daten anhand der Stammdaten aus Ihrem ERP-System (zum Beispiel Lieferantenkonten und Bestellungen) validiert werden. Siehe [Master Data Lookup](document-processing/master-data-lookup.md).
  * **List of Values**: vordefinierte Wertelisten für Dropdown-Felder und die Datenvalidierung. Siehe [List of Values](document-processing/list-of-values.md).
  * **Rule Management**: Regeln zur Konfliktlösung für den Abgleich von Rechnungen mit Bestellungen, einschließlich Toleranzeinstellungen und Genehmigungsworkflows. Siehe [Rule Manager](document-processing/rule-manager/README.md).
* **E-Documents**: Validierungsregeln, Benachrichtigungsrouting und Steuercode-Zuordnung für elektronische Rechnungen. Siehe [E-Documents](document-processing/e-documents/README.md).
* **Export**: wie und wohin verarbeitete Dokumente gesendet werden, per Webhook, SFTP, SMB oder über die Infor-Integrationen (IDM, ION, M3). Ziele für Infor ERP / SAP werden hier konfiguriert. Siehe [Export](document-processing/export/README.md).
* **Due Date Calculation**: wie Rechnungs- und Skontofälligkeiten berechnet werden. Siehe [Due Date Calculation](document-processing/due-date-calculation.md).
* **Module**: optionale Funktionen ein- oder ausschalten, etwa PO Dashboard, Auto Accounting, Supplier Portal, Workflow Builder und QR-Code Extraction. Siehe [Module](document-processing/module/README.md).
* **Decision Trees**: regelbasierte Entscheidungslogik mit einem visuellen Designer und mehreren Policies (Unique, First, Priority, Collect und weitere). Siehe [Decision Trees](document-processing/decision-trees/README.md).

## 3. Kommunikation & Benachrichtigungen

Steuern Sie, wie DocBits mit Benutzern kommuniziert.

* **Email Notification**: E-Mail-Benachrichtigungen für Ereignisse der Dokumentenverarbeitung und Statusänderungen. Siehe [Email Notification](global-settings/email-notification/README.md).
* **Email Templates**: wiederverwendbare E-Mail-Vorlagen für Benachrichtigungen, nach Dokumenttyp organisiert. Siehe [E-Mail-Vorlagen](global-settings/e-mail-templates.md).

## 4. System und Administration

Verwalten Sie Integrationen, überwachen Sie die Systemaktivität und sorgen Sie für Sicherheit.

* **Integration & SSO**: API-Schlüssel für externe Integrationen und Single Sign-On mit Identitätsanbietern. Siehe [Integration](global-settings/integration/README.md).
* **[Drittanbieter-Integrationen](third-party-integrations.md)** – Verbindungen zu Infor ION und Vertex Tax einrichten und den Lesezugriff auf Infor-Daten festlegen.
* **Watchdog**: automatischer Dokumentenimport aus lokalen Verzeichnissen. Siehe [Watchdog](../setup/watchdog/README.md).
* **Dashboard**: Dashboard-Verhalten wie Filter, Exporteinstellungen, Aktionsberechtigungen und Statusanzeige. Siehe [Dashboard](global-settings/dashboard/README.md).
* **Activity & Audit**: Systemereignisse und Audit-Trails zu Anmeldungen und Änderungen in Ihrer Organisation. Siehe [Access Audit](log-settings/access-audit.md) und [Analytics](log-settings/analytics.md).
* **System Licenses**: Informationen zu API-Lizenzen und deren Nutzung. Siehe [System Licenses](api-licenses.md).
  * **Cache Management**: automatische Intervalle (TTL) zum Leeren der Caches. Siehe [Cache Management](cache-management.md).
  * **Fulltext Search Settings**: Volltextsuche über Ihre Dokumente und Daten (erfordert das Modul Fulltext Search). Siehe [Fulltext Search Settings](log-settings/fulltext-search-settings.md).

## 5. Lieferanteneinstellungen

Konfigurieren Sie das Supplier Portal und lieferantenbezogene Workflows. Siehe [Supplier Settings](supplier-setting/README.md).

* **Supplier General Settings**: Einladungsfelder, Workflow-Status (Not Invited, Open, Pending Registration, Approved, Rejected) und Genehmigungseinstellungen.
* **Email Templates**: E-Mail-Vorlagen für die Kommunikation mit Lieferanten.
* **Supplier Layout**: Layout und Erscheinungsbild des Supplier Portal.
* **Export Configuration**: wie Lieferantendaten in externe Systeme exportiert werden.
* **Supplier Group**: Gruppen, die Ihre Lieferanten kategorisieren.
* **User and Supplier Group Mapping**: interne Benutzer mit Lieferantengruppen verknüpfen, um Sichtbarkeit und Zugriff zu steuern.
