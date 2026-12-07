# Modul

<figure><img src="../../../../.gitbook/assets/site-extra-modules-order-finance-en.png" alt="Module für Bestellung und Finanzen in ihrer vorhandenen Konfiguration."><figcaption><p>Module für Bestellung und Finanzen in ihrer vorhandenen Konfiguration.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/site-extra-modules-document-integration-de.png" alt="Module der Dokumentintegration: Skripte, Dokumentenscan, Barcode-Extraktion und benutzerdefinierte Stammdaten."><figcaption><p>Module der Dokumentintegration: Skripte, Dokumentenscan, Barcode-Extraktion und benutzerdefinierte Stammdaten.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/module-dashboards-card-en-20261109.png" alt="Die Karte Dashboards unter Settings → Document Processing → Module → Dashboards &amp; Analytics: die Schalter Advance Shipment Dashboard, Invoice Dashboard mit seinem Invoice Date Limit, Fact Sheet PDF, Invoice Document, Full text search, Analytics dashboard, Change log und Touchless Intelligence sowie unter dem letzten Schalter die vier Felder des Touchless-Berichts."><figcaption><p>Die Karte Dashboards mit den Schaltern und den Feldern des Touchless-Berichts.</p></figcaption></figure>

Module sind optionale Funktionen, die Sie für Ihre Organisation ein- oder ausschalten. Wenn Sie ein Modul einschalten, steht seine Funktion den Benutzern zur Verfügung; einige Module brauchen außerdem weitere Einrichtung oder ein zusätzliches Abonnement, wie unten vermerkt.

Sie finden sie unter **Settings → Document Processing → Module** (Seitenleistengruppe **Dokumentenverarbeitung**). Die Module verteilen sich auf drei Seiten: **Order & Finance**, **Dashboards & Analytics** und **Document Integration**. Hat ein Modul eine eigene Anleitung, ist sie in den Tabellen verlinkt.

## Bestellung

Einstellungen für PO Matching und Validierung.

| Einstellung | Beschreibung |
|---------|-------------|
| **Auto Export if PO matched 100%** | Ermöglicht den automatischen Export des aktuellen Dokuments bei vollständig erfolgreichem Bestellabgleich, sofern auch die konfigurierten Validierungs-, Genehmigungs- und Exportvoraussetzungen erfüllt sind. Siehe [Auto Export if PO matched 100%](auto-export-if-po-matched-100.md). |
| **PO Dashboard** | Aktiviert das Bestellungs-Dashboard. Enthält das Feld **PO Date Limit**, um die Bestelldaten nach Datum einzugrenzen. |
| **PO Shipment Order** | Aktiviert die Verarbeitung von Lieferaufträgen, die mit Bestellungen verknüpft sind. Siehe [PO Shipment Order](po-shipment-order-setting.md). |
| **Shipment Order Dashboard** | Aktiviert ein eigenes Dashboard für Lieferaufträge. |

## Automatische Kontierung

| Einstellung | Beschreibung |
|---------|-------------|
| **Auto Accounting** | Aktiviert die automatische Kontierung für Dokumente. Wählen Sie den ERP-Typ (zum Beispiel Infor ERP / SAP oder M3). |

## Dashboards

| Einstellung | Beschreibung |
|---------|-------------|
| **Advance Shipment Dashboard** | Dashboard zur Überwachung von Aktivitäten rund um Lieferavise. |
| **Invoice Dashboard** | Dashboard zur Rechnungsüberwachung und -analyse. Bei eingeschaltetem Schalter begrenzt **Invoice Date Limit** die Rechnungen, die das Dashboard lädt, auf diejenigen ab diesem Datum. |
| **Full Text Search** | Aktiviert die Volltextsuche über Dokumente hinweg. Siehe [Fulltext Search](fulltext-search.md). |
| **Analytics Dashboard** | Aktiviert das Analytics-Übersichts-Dashboard und seinen Touchless-Intelligence-Bericht. |
| **Change log** | Aktiviert das Änderungsprotokoll (Change Log). |
| **Touchless Intelligence** | Aktiviert den Touchless-Intelligence-Bericht. Die Ziel- und Kostenwerte des Berichts legen Sie in den Feldern unter dem Schalter fest. |

### Einstellungen für den Touchless-Bericht

Der Touchless-Bericht zeigt, wie viele Dokumente ohne Bearbeitungseingriff durchgelaufen sind und was ein Eingriff kostet. Er braucht zwei Gruppen von Werten: das Ziel, an dem er misst, und die Kostenansicht. Beides sind Organisationseinstellungen.

Die vier Felder unter dem Schalter **Touchless Intelligence** werden angezeigt, solange **Analytics dashboard** eingeschaltet ist. Lassen Sie ein Feld leer, um den Standard zu verwenden, der in seinem Platzhalter steht: 70 %, 6 min, 40 pro Stunde, EUR. DocBits speichert ein Feld, sobald Sie es verlassen, und speichert keinen Wert, den es nicht verwenden kann.

<figure><img src="../../../../.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="Der Schalter Touchless Intelligence der Karte Dashboards mit dem Hinweis „Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)“ und den Feldern Touchless target (pure rate) mit Prozentzeichen, Minutes per AP intervention mit dem Suffix min, Cost per AP hour und Currency (ISO code)."><figcaption><p>Die Felder des Touchless-Berichts erscheinen unter dem Schalter Touchless Intelligence.</p></figcaption></figure>

| Einstellung | Standard | Was sie steuert |
|---------|---------|------------------|
| **Touchless target (pure rate)** | 70 % | Der Anteil der Dokumente, der ohne Bearbeitungseingriff durchlaufen soll. Der Bericht verwendet ihn als Zielmarke im Quotendiagramm. |
| **Minutes per AP intervention** | 6 min | Die Zeit, die ein AP-Mitarbeiter braucht, um ein Dokument zu korrigieren und freizugeben. |
| **Cost per AP hour** | 40 | Die Kosten einer Stunde AP-Arbeit in der unten genannten Währung. |
| **Currency (ISO code)** | EUR | Die Währung der Kostenansicht als dreibuchstabiger ISO-4217-Code wie `EUR`, `CHF` oder `USD`. DocBits speichert den Code in Großbuchstaben und weist einen Wert zurück, der kein Währungscode ist. |

Der Bericht und seine Berechnung sind im [Leitfaden zu Touchless Intelligence](../../../analytics-dashboard/touchless-intelligence/README.md) beschrieben.

## Datenbankzugriff

| Einstellung | Beschreibung |
|---------|-------------|
| **DB Access** | Aktiviert den direkten Datenbankzugriff für die Organisation. Siehe [Direkter Datenbankzugriff](how-to-create-database-access-for-a-specific-organization-user/README.md). |

## KI-Dashboard

Diese Schalter sind im Abschnitt **AI Dashboard** auf der Seite **Settings → Document Processing → Module → Dashboards & Analytics** gruppiert. **AI Document Warehouse** erfordert ein Clickhouse-Abonnement; **Clickhouse Direct Access** und **Supplier Statistics** erscheinen erst, wenn **AI Document Warehouse** eingeschaltet ist.

| Einstellung | Beschreibung |
|---------|-------------|
| **AI Document Warehouse** | KI-gestützte Analysen des Dokumenten-Warehouse. |
| **Clickhouse Direct Access** | Aktiviert den direkten Zugriff auf die Clickhouse-Datenbank. |
| **Supplier Statistics** | Aktiviert Statistiken und Berichte auf Lieferantenebene. Siehe die Benutzeranleitung [Supplier Statistics](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md). |

## Versand und Lieferanten

| Einstellung | Beschreibung |
|---------|-------------|
| **Supplier Portal** | Aktiviert das Lieferantenportal für die Zusammenarbeit mit Lieferanten. |

## Dokumenttyp

| Einstellung | Beschreibung |
|---------|-------------|
| **Workflow Builder** | Dokumentenverarbeitungs-Workflows erstellen und anpassen. |
| **Annotation Mode** | Ermöglicht Benutzern, Dokumente in der Validierungsansicht zu annotieren. Siehe [Annotation Mode](annotation-mode.md). |
| **Show Report** | Aktiviert die Berichtserstellung für Dokumente. |
| **Inbound Emails** | Aktiviert die Verarbeitung eingehender E-Mails pro Dokumenttyp. Siehe [Inbound Emails](inbound-emails.md). |
| **Models & Labels** | KI-Modelle und Labels für die Dokumentenerkennung verwalten. |
| **Document Script** | Aktiviert benutzerdefinierte Skripte für die Dokumentenverarbeitung. |
| **Document Scan** | Aktiviert die Dokumentenscan-Funktion. Siehe [Doc Scan](doc-scan.md). |
| **Bar-Code/QR Code Extraction** | Extrahiert Barcode-/QR-Code-Daten aus Dokumenten. Wählen Sie die unterstützten Codetypen. Siehe [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md). |
| **Custom Master Data** | Aktiviert benutzerdefinierte Stammdatenfelder. |
| **Tasks & Notifications** | Aktiviert die Aufgabenverwaltung und Benachrichtigungsfunktionen. Enthält den Schalter **Dashboard Tasks Count**. Siehe [Tasks & Notifications](tasks-and-notifications.md). |
| **DocBits Operator** | Aktiviert die Browser-Automatisierung DocBits Operator. |
| **DocNet** | Aktiviert die Dokumentenvernetzung DocNet. |
| **IDM ACL Updater** | Aktualisiert die Zugriffssteuerungslisten (ACLs) von Infor Document Management. Laden Sie eine ION-Mapping-Datei hoch und konfigurieren Sie die Zuordnungen von Infor-Doctype zu ACL. Siehe [IDM ACL Updater](idm-acl-updater.md). |
| **Barcode Assignment** | Aktiviert die Zuweisung von Barcodes zu Dokumenten. Siehe [Barcode Assignment](barcode-assignment.md). |
| **Set Negative Sign For Credit Notes** | Setzt bei Gutschriftsbeträgen automatisch ein negatives Vorzeichen. Siehe [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md). |

## BOD-Verbindungsstream

| Einstellung | Beschreibung |
|---------|-------------|
| **BOD Connection Stream** | Aktiviert die BOD-Integration (Business Object Document). Zeigt den für die Verbindung verwendeten **Stream Name** an. |

## Analysen

| Einstellung | Beschreibung |
|---------|-------------|
| **Use PostgreSQL for Quality Analytics** | Wechselt zwischen Prometheus (Echtzeit, wird bei Deployments zurückgesetzt) und PostgreSQL (dauerhaft 90 Tage, Trendanalyse, Felder mit der schlechtesten Leistung). |

## Integration von Vertex Tax

| Einstellung | Beschreibung |
|---------|-------------|
| **Vertex Tax Integration** | Aktiviert die Steuerberechnung mit Vertex. Konfigurieren Sie **Base URL**, **Client ID** und **Client Secret**. Prüfen Sie die Verbindung mit **Test Connection**. |

## Video-Tutorial: Einstellungsübersicht und Module

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/de.mp4" %}
Einstellungsübersicht und Module in DocBits
{% endembed %}

Das Video zeigt die fünf Gruppen der Einstellungsübersicht, die Suche und die Schnellzugriffe sowie was die drei Modulseiten steuern.
