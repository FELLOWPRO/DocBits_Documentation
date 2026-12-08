# Modul

<figure><img src="../../../../.gitbook/assets/site-extra-modules-order-finance-en.png" alt="Module für Bestellung und Finanzen in ihrer vorhandenen Konfiguration."><figcaption><p>Module für Bestellung und Finanzen in ihrer vorhandenen Konfiguration.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/site-extra-modules-document-integration-de.png" alt="Module der Dokumentintegration: Skripte, Dokumentenscan, Barcode-Extraktion und benutzerdefinierte Stammdaten."><figcaption><p>Module der Dokumentintegration: Skripte, Dokumentenscan, Barcode-Extraktion und benutzerdefinierte Stammdaten.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/module-dashboards-card-en-20261109.png" alt="Die Karte Dashboards unter Einstellungen → Modul → Dashboards &amp; Analytics: die Schalter Advance Shipment Dashboard, Invoice Dashboard mit seinem Invoice Date Limit, Fact Sheet PDF, Invoice Document, Full text search, Analytics dashboard, Change log und Touchless Intelligence sowie unter dem letzten Schalter die vier Felder des Touchless-Berichts."><figcaption><p>Die Karte Dashboards mit den Schaltern und den Feldern des Touchless-Berichts.</p></figcaption></figure>

Module sind optionale Funktionen, die Sie für Ihre Organisation ein- oder ausschalten. Wenn Sie ein Modul einschalten, steht seine Funktion den Benutzern zur Verfügung; einige Module brauchen außerdem weitere Einrichtung oder ein zusätzliches Abonnement, wie unten vermerkt.

Sie finden die Module unter **Einstellungen → Modul** (Seitenleistengruppe **Dokumentenverarbeitung**). Sie verteilen sich auf drei Seiten: **Order & Finance**, **Dashboards & Analytics** und **Document Integration**. Nur Administratoren können diese Seiten öffnen. Hat ein Modul eine eigene Anleitung, ist sie in den Tabellen verlinkt.

{% hint style="info" %}
**Änderungen werden sofort gespeichert.** Jeder Schalter und jede Liste auf diesen Seiten wird in dem Moment gespeichert, in dem Sie sie ändern, und es erscheint eine kurze Bestätigung. Es gibt keine seitenweite Schaltfläche **Save**; die Ausnahmen sind in den Tabellen genannt. Die Einstellungen gelten für die gesamte Organisation, nicht für einen einzelnen Dokumenttyp. Mit **Search Settings** finden Sie eine Einstellung: Karten ohne Treffer werden abgeblendet.
{% endhint %}

Schalter, die eine kostenpflichtige Funktion starten (**Workflow Builder**, **Document scan**, **DocBits Operator**, **AI Workforce**, **Supplier Portal** und **BOD Connection Stream**), zeigen zuerst einen Bestätigungs- oder Tarifdialog. Der Schalter bleibt ausgeschaltet, bis Sie bestätigen. Prüfen Sie im Dialog den Tarif und Ihre Vertragsbedingungen.

## Bestellung & Finanzen

Diese Seite steuert alles rund um Bestellungen, Kontierung und Kundenaufträge. Sie hat vier Karten. **Purchase Order** ist geöffnet, wenn Sie die Seite aufrufen; die anderen sind eingeklappt, bis Sie darauf klicken:

| Karte | Wofür sie gedacht ist |
|------|----------------|
| **Purchase Order** (*PO Matching & Validation*) | Automatischer Export nach dem Bestellabgleich, die Bestell- und Lieferdashboards, das Lieferpanel im Bestellabgleich |
| **Auto accounting** | Automatische Kontenzuordnung für Rechnungen |
| **Vertex Tax Integration** | Nur ein Hinweis: Vertex wird unter **Einstellungen → Third-party integrations** konfiguriert |
| **Order Intake** | Kundenaufträge per E-Mail oder eingefügtem Text. Nur sichtbar, wenn Ihre Organisation AI Workforce (DocNet) hat. Siehe [Auftragseingang](../../../../end-user-and-partner-section/end-user-section/order-intake.md) |

### Bestellung (Purchase Order)

Mit dieser Karte legen Sie fest, wie weit der Bestellabgleich selbstständig handeln darf und welche Bestelldashboards Ihre Benutzer sehen. Alle Schalter sind ausgeschaltet, bis Sie sie einschalten.

| Einstellung | Standard | Was sie bewirkt | Wer sie ändern sollte |
|---------|---------|--------------|----------------------|
| **Auto Export if PO matched 100%** | Aus | Lässt DocBits eine Rechnung unmittelbar nach **Auto Match** auf dem Bildschirm für den Bestellabgleich selbst exportieren. Öffnet ein Benutzer den Abgleichbildschirm (über die Schaltfläche **PO** im Validierungsbildschirm oder über das Dashboard), gleicht DocBits die Rechnung mit der Bestellung ab und exportiert sie ohne weiteren Klick, wenn der Abgleich vollständig ist und nichts aussteht. Die Einstellung ändert nichts daran, wie Dokumente beim Import oder in DocFlow-Workflows exportiert werden. Rechnungen werden dann ohne menschlichen Blick auf den Abgleich exportiert; schalten Sie die Einstellung deshalb nur ein, wenn Ihre Abgleichregeln verlässlich sind. Siehe [Auto Export if PO matched 100%](auto-export-if-po-matched-100.md). | Ein Finanzadministrator, der den Regeln des Bestellabgleichs vertraut |
| **PO dashboard** | Aus | Fügt das Dashboard **Purchase Order** zum linken Menü hinzu. Es ändert keine Daten. | Administratoren |
| **PO Date Limit** | Leer | Erscheint neben dem Schalter **PO dashboard**, solange dieser eingeschaltet ist. Lieferanten, die ihre Bestellungen im Lieferantenportal öffnen, sehen nur Bestellungen, die nach diesem Datum angelegt wurden. Klicken Sie auf den Kalender, wählen Sie das Datum und klicken Sie auf **Save**; mit **Close** verlassen Sie den Dialog ohne Speichern. Leer bedeutet, dass alle Bestellungen angezeigt werden. Ihr eigenes Dashboard wird dadurch nicht gefiltert. | Administratoren, die mit dem Lieferantenportal arbeiten |
| **PO Shipment Order** | Aus | Zeigt das Panel **PO Shipment Order** (versendete, fakturierte und offene Menge je Position) im Bildschirm für den Bestellabgleich. Es braucht Lieferdaten aus Ihrem ERP und hat keine Auswirkung auf den Export. Siehe [PO Shipment Order](po-shipment-order-setting.md). | Administratoren, deren ERP Wareneingangsdaten liefert |
| **Shipment Order Dashboard** | Aus | Fügt das Dashboard **Shipment Order** zum linken Menü hinzu. Es funktioniert unabhängig von **PO Shipment Order**. | Administratoren |

Neben **Auto Export if PO matched 100%** hat jeder Dokumenttyp eine eigene Berechtigung **Auto Match and Export permission** (Dokumenttyp **More settings → Purchase Order**). Prüfen Sie beide, wenn der automatische Export nicht wie erwartet funktioniert.

### Automatische Kontierung (Auto accounting)

Die automatische Kontierung schlägt Konto- und Dimensionszuordnungen für Rechnungen vor. Schalten Sie sie nur ein, wenn die Stammdaten für Ihr ERP vorliegen. Das Info-Symbol neben dem Schalter erinnert daran, dass sie nur für **Rechnungen** funktioniert.

| Einstellung | Standard | Was sie bewirkt |
|---------|---------|--------------|
| **Auto accounting** | Aus | Macht die Aktion **Auto Accounting** für Rechnungen verfügbar. |
| **Type** | LN | Ihr Kontierungsmodell, **LN** oder **M3**. Es bestimmt, welche Felder darunter erscheinen. Wurde der Typ nie gespeichert, wird **LN** angezeigt; prüfen Sie den Typ deshalb, bevor Sie Auto accounting einschalten, denn ein falscher Typ bricht die Kontenzuordnung. |
| **Accounts** | Leer | Die Stammdatenliste, die Ihre Konten enthält, zum Beispiel *chartofaccounts*. Erscheint, wenn Auto accounting eingeschaltet ist. |
| **Dimension Range Dropdown** | Leer | Die Stammdatenliste mit den Dimensionsbereichen. Wird für beide Typen angezeigt; mit dem x lässt sie sich leeren. |
| **Dimension List Name** (nur LN) | Leer | Die Stammdatenliste mit den Dimensionen. |
| **General Dropdown** (nur M3) | Leer | Die Stammdatenliste mit den allgemeinen Dimensionen. Kann geleert werden. |
| **PO Account List Name** (nur M3) | Leer | Die Stammdatenliste mit den Konten für bestellbasierte Buchungen. |
| **Kontierungszeilen bei Änderung der Steuerdaten löschen** | Aus | Ein: Hat eine Rechnung bereits Kontierungszeilen und ändert ein Benutzer **Net Amount**, **Tax Code** oder **Tax Country** einer Steuerzeile, fragt DocBits nach einer Bestätigung und entfernt dann die Kontierungszeilen, damit keine veralteten Zeilen exportiert werden. Mit **Cancel** bleibt der ursprüngliche Wert erhalten. Aus: Solche Änderungen lassen die Zeilen unverändert. Eine Änderung des **Invoice Sub Type** löscht die Zeilen immer. Benutzer verlieren manuelle Kontierungsarbeit, wenn sie bestätigen. |

Die wählbaren Listen stammen aus den Stammdaten, die Sie unter **Einstellungen → Lookup Master Data** importieren. Siehe die Anleitungen für [LN](../../../../infor-integration-and-configuration/importing-customer-master-data/ln/auto-accounting.md) und [M3](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/auto-accounting.md) sowie die [Testanleitung](../../../setup/testing/auto-accounting/README.md).

### Vertex Tax Integration

Die Karte **Vertex Tax Integration** auf dieser Seite enthält keine Felder mehr. Sie zeigt den Hinweis *Vertex Tax is now configured under Third-party integrations* und die Schaltfläche **Open Vertex Tax**, die Sie zu **Einstellungen → Third-party integrations → Vertex Tax** (Seitenleistengruppe **System & Administration**) führt. Verbindungsdaten, Toleranz und Auslöser sind unter [Vertex Tax Verifizierung](../../global-settings/document-types/more-settings/vertex-tax-verification.md) beschrieben.

### Auftragseingang (Order Intake)

Die Karte **Order Intake** steuert den Agenten, der Kundenaufträge in geprüfte Verkaufsaufträge umwandelt: Aktivierung, bei welchen Abweichungen der Agent den Kunden zurückfragen darf, was er selbstständig senden oder exportieren darf, erforderliche Auftragsdaten, Abgleichschwellen, die Preisprüfung und der ERP-Export. Jeder Punkt ist unter [Auftragseingang](../../../../end-user-and-partner-section/end-user-section/order-intake.md#aktivieren) erklärt.

## Dashboards

Die Seite **Dashboards & Analytics** hat vier Karten in dieser Reihenfolge: **Dashboards**, **AI Dashboard**, **Analytics** und **Database Access**. Nur **Dashboards** ist geöffnet, wenn Sie die Seite aufrufen; mit einem Klick auf eine Kartenüberschrift öffnen Sie die anderen (beim nächsten Aufruf der Seite sind die Karten wieder geschlossen). Mit **Search Settings** finden Sie eine Einstellung; Karten ohne Treffer werden abgeblendet. Jeder Schalter auf dieser Seite wird gespeichert, sobald Sie ihn anklicken; es gibt keine Schaltfläche Save. Die folgenden Abschnitte folgen den Karten. Eine Einstellung ändert ein Administrator, und sie gilt für die gesamte Organisation.

Die Karte **Dashboards** schaltet die Dashboards und Suchfunktionen ein, die Benutzer in der Anwendung sehen.

| Einstellung | Standard | Was sie bewirkt | Gut zu wissen |
|---------|---------|--------------|--------------|
| **Advance Shipment Dashboard** | Aus | Zeigt das Dashboard für Lieferavise (ASN) und seinen Menüeintrag. | Schalten Sie es ein, wenn Sie Lieferavise erhalten und überwachen möchten. Dieselbe Einstellung erscheint auch in den Einstellungen für Versand und Lieferanten (Shipping & Supplier); eine Änderung an einer Stelle gilt daher an beiden. |
| **Invoice Dashboard** | Aus | Gibt Ihren Lieferanten und Benutzern das Rechnungsdashboard. Solange der Schalter eingeschaltet ist, erscheinen drei weitere Punkte: **Invoice Date Limit**, **Fact Sheet PDF** und **Invoice Document**. | Beim Ausschalten werden das Dashboard und die drei Punkte ausgeblendet. Schalten Sie ihn nur ein, wenn Rechnungsdaten für die Nutzer des Dashboards sichtbar sein sollen. |
| **Invoice Date Limit** | Leer (angezeigt als „-“) | Begrenzt das Dashboard auf Rechnungen, die nach dem gewählten Datum angelegt wurden. | Klicken Sie auf das Kalendersymbol, wählen Sie ein Datum und klicken Sie im Popup auf **Save**. **Close** lässt den gespeicherten Wert unverändert. Das Datum wird in Ihrem eigenen Datumsformat angezeigt. Das (i)-Symbol neben dem Feld sagt: „If date is set, suppliers will be shown invoices created after this date.“ Ein zu spätes Datum blendet Rechnungen für Ihre Lieferanten aus. |
| **Fact Sheet PDF** | Aus | Zeigt jede Rechnung als erzeugtes Datenblatt-PDF als Rechnungsvorschau. | Nur eine der Optionen **Fact Sheet PDF** und **Invoice Document** kann eingeschaltet sein. Wenn Sie eine einschalten, wird die andere ausgeschaltet und die gespeicherte Rechnungsvorschau zurückgesetzt. |
| **Invoice Document** | Aus | Zeigt das ursprüngliche Rechnungsdokument als Rechnungsvorschau. | Siehe **Fact Sheet PDF**. Wählen Sie dies, wenn Lieferanten das Dokument so sehen sollen, wie es eingegangen ist. |
| **Full text search** | Aus | Schaltet die Suche im Inhalt Ihrer Dokumente ein. | Das Einschalten öffnet einen Abonnementdialog; der Suchindex wird angelegt, nachdem Sie bestätigt haben. Das Ausschalten wird sofort gespeichert, **löscht den Suchindex** und schaltet auch die Vektorsuche-Optionen der Fulltext-Search-Einstellungen aus. Beim erneuten Einschalten werden die Vektoroptionen nicht wieder eingeschaltet, und der Index muss neu aufgebaut werden. Planen Sie das Ausschalten mit Ihren Administratoren. Siehe [Fulltext Search](fulltext-search.md). |
| **Analytics dashboard** | Aus | Schaltet den Analysebereich und den Touchless-Intelligence-Bericht ein. | Braucht das **AI Document Warehouse** der Karte **AI Dashboard**. Solange dieses ausgeschaltet ist, ist der Schalter grau, und das orange Informationssymbol sagt „Requires AI Document Warehouse subscription“. Benutzer können die Analysen nur öffnen, wenn sie Administratoren sind oder ihre Rolle die Berechtigung Analytics Dashboard erhalten hat. |
| **Change log** | Aus | Schaltet das Änderungsprotokoll (Change Log) ein, die Historie der Änderungen an Ihren Objekten. | Braucht ebenfalls das **AI Document Warehouse** und ist auf dieselbe Weise grau. Wird das Warehouse später ausgeschaltet, behalten **Analytics dashboard** und **Change log** ihren letzten Wert, lassen sich aber nicht ändern, bis das Warehouse wieder eingeschaltet ist. |
| **Touchless Intelligence** | Aus | Zeigt die Touchless-Intelligence-Seiten in der Anwendung. | Arbeitet mit **Analytics dashboard** zusammen: Der Bericht öffnet sich nur, wenn **Analytics dashboard** eingeschaltet ist und der Benutzer Zugriff hat. Anders als die beiden Schalter darüber ist dieser Schalter nicht grau, solange das Warehouse ausgeschaltet ist. |

### Einstellungen für den Touchless-Bericht

Der Touchless-Bericht zeigt, wie viele Dokumente ohne Bearbeitungseingriff durchgelaufen sind und was ein Eingriff kostet. Er braucht zwei Gruppen von Werten: das Ziel, an dem er misst, und die Kostenansicht. Beides sind Organisationseinstellungen.

Die vier Felder unter dem Schalter **Touchless Intelligence** werden angezeigt, solange **Analytics dashboard** eingeschaltet ist. Unter den Schaltern erinnert ein Hinweis daran, dass ein leeres Feld den Standard verwendet (70 %, 6 min, 40 pro Stunde, EUR). DocBits speichert ein Feld, sobald Sie es verlassen, und speichert keinen Wert, den es nicht verwenden kann: Eine rote Meldung unter dem Feld bedeutet, dass der Wert nicht gespeichert wurde. Ein Dezimalkomma oder -punkt wird akzeptiert.

<figure><img src="../../../../.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="Der Schalter Touchless Intelligence der Karte Dashboards mit dem Hinweis „Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)“ und den Feldern Touchless target (pure rate) mit Prozentzeichen, Minutes per AP intervention mit dem Suffix min, Cost per AP hour und Currency (ISO code)."><figcaption><p>Die Felder des Touchless-Berichts erscheinen unter dem Schalter Touchless Intelligence.</p></figcaption></figure>

| Einstellung | Standard | Erlaubte Werte | Was sie steuert |
|---------|---------|----------------|------------------|
| **Touchless target (pure rate)** | 70 % | Mehr als 0 und bis zu 100 | Der Anteil der Dokumente, der ohne Bearbeitungseingriff durchlaufen soll. Der Bericht verwendet ihn als Zielmarke im Quotendiagramm. Setzen Sie ihn auf das Ziel, das Ihre Organisation für die Automatisierung vereinbart hat. |
| **Minutes per AP intervention** | 6 min | Mehr als 0 und bis zu 480 | Die Zeit, die ein AP-Mitarbeiter braucht, um ein Dokument zu korrigieren und freizugeben. Wird für die Kostenansicht verwendet; nehmen Sie Ihren eigenen gemessenen Durchschnitt. |
| **Cost per AP hour** | 40 | 0 bis 10.000 | Die Kosten einer Stunde AP-Arbeit in der unten genannten Währung. Der Wert 0 ist erlaubt. |
| **Currency (ISO code)** | EUR | Ein dreibuchstabiger ISO-4217-Code wie `EUR`, `CHF` oder `USD` | Die Währung der Kostenansicht. DocBits speichert den Code in Großbuchstaben und weist einen Wert zurück, der kein Währungscode ist. |

Eine Änderung dieser Werte ändert die Zielmarke und die Kostenzahlen des Berichts, nicht die Verarbeitung der Dokumente. Die API prüft die gespeicherten Werte erneut und verwendet für einen Wert, mit dem sie nicht arbeiten kann, den Standard. Der Bericht und seine Berechnung sind im [Leitfaden zu Touchless Intelligence](../../../analytics-dashboard/touchless-intelligence/README.md) beschrieben.

## KI-Dashboard (AI Dashboard)

Die Karte **AI Dashboard** enthält das Analyse-Warehouse. Sie ist geschlossen, wenn Sie die Seite aufrufen.

| Einstellung | Standard | Was sie bewirkt | Gut zu wissen |
|---------|---------|--------------|--------------|
| **AI Document Warehouse** | Aus | Kopiert Ihre Dokumentdaten für Analysen in ein Clickhouse-Warehouse. | Braucht ein Clickhouse-Abonnement: Ein Dialog bittet vor dem Einschalten um Bestätigung; bis Sie bestätigen, bleibt der Schalter aus. Er schaltet **Analytics dashboard** und **Change log** auf der Karte Dashboards sowie die beiden folgenden Einstellungen frei. Beim Ausschalten wird auch die Reporting Engine ausgeschaltet und ihre Zugangsdaten werden gelöscht. |
| **Reporting Engine** (nur sichtbar, solange das Warehouse eingeschaltet ist; ältere Screenshots nennen sie **Clickhouse Direct Access**) | Aus | Erzeugt Lesezugangsdaten, damit BI-Werkzeuge das Warehouse direkt lesen können. | Zeigt **Username**, **Password**, **Database**, **Host**, **Port** und die Liste **Available tables for report**; mit dem Kopiersymbol neben einem Wert kopieren Sie ihn. Das Passwort wird im Klartext angezeigt: Geben Sie keine Screenshots dieser Karte weiter und geben Sie die Daten nur an Personen, die die Analysedaten Ihrer Organisation lesen dürfen. Beim Ausschalten werden die Zugangsdaten gelöscht. |
| **Supplier Statistics** (nur sichtbar, solange das Warehouse eingeschaltet ist) | Aus | Schaltet die Lieferantenstatistiken ein. | DocBits schaltet auch die von den Statistiken verwendete Bestellgruppierung ein. Siehe die Benutzeranleitung [Supplier Statistics](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md). |

## Datenbankzugriff (Database Access)

Die Karte **Database Access** ist geschlossen, wenn Sie die Seite aufrufen.

| Einstellung | Standard | Was sie bewirkt | Gut zu wissen |
|---------|---------|--------------|--------------|
| **DB Access** | Aus | Gibt Ihrer Organisation einen schreibgeschützten Datenbankbenutzer für SQL- und BI-Werkzeuge. | Das Einschalten öffnet einen Abonnementdialog. Nach Ihrer Bestätigung erscheinen **Username**, **Password**, **Database**, **Host**, **Port** und die Liste **Available tables for report**, jeweils mit einem Kopiersymbol. Beim Ausschalten werden die Zugangsdaten entfernt. Siehe [Direkter Datenbankzugriff](how-to-create-database-access-for-a-specific-organization-user/README.md). |

**Reporting Engine** (Karte AI Dashboard) und **DB Access** sind zwei verschiedene Zugänge: Der erste liest das Analyse-Warehouse, der zweite die Datenbank der Anwendung. Behandeln Sie die Zugangsdaten beider als vertraulich.

## Versand und Lieferanten (Shipping & Supplier)

Diese Karte befindet sich auf der Seite **Document Integration**. Sie ist standardmäßig geschlossen; öffnen Sie sie, um den Schalter zu sehen.

| Einstellung | Beschreibung |
|---------|-------------|
| **Supplier Portal** | Schaltet das Lieferantenportal für die Zusammenarbeit mit Lieferanten ein. **Wirkung:** Der Schalter macht das Portal nur für Ihre Organisation verfügbar; er lädt keine Lieferanten ein und registriert keine. **Abhängigkeiten:** Das Einschalten öffnet einen Abonnementdialog, und die Einstellung wird erst nach Ihrer Bestätigung gespeichert; das Ausschalten wird direkt gespeichert. **Standard:** aus. Die Einrichtung des Portals und die Einladungen beschreibt die [Anleitung zum Lieferantenportal](../../../setup/supplier-portal/README.md). |

## Dokumenttyp (Document Type)

Diese Karte befindet sich auf der Seite **Document Integration** und ist standardmäßig geöffnet. Die Einstellungen erscheinen in der Reihenfolge der Tabelle. Sofern eine Zeile nichts anderes sagt, ist ein Schalter **aus**, bis ein Administrator ihn einschaltet, und er wird sofort gespeichert.

| Einstellung | Was sie bewirkt und wann Sie sie ändern | Abhängigkeiten, Wirkung und Risiko |
|---------|------------------------------------|-------------------------------|
| **Workflow Builder** | Der Hauptschalter für DocFlow, die Workflow-Engine für Weiterleitung, Genehmigungsschritte, Bedingungen und Folgeaktionen. Schalten Sie ihn ein, wenn Dokumente definierten Schritten folgen müssen. Ein Dialog fragt nach dem Tarif (DocFlow Standard, optional DocFlow Advanced). | Das Einschalten startet ein Abonnement; die Einstellung wird erst nach Ihrer Bestätigung aktiviert. **Das Ausschalten kündigt das Abonnement und stoppt alle Workflows der Organisation.** Stimmen Sie sich vorher mit den Verantwortlichen der Workflows und dem Vertrag ab. Siehe [Workflow Builder](workflow-builder.md). |
| **Annotation Mode** | Benutzer können in Validierung und Genehmigung Notizen auf einem Dokument platzieren. Annotationen werden beim Export des Dokuments nach Infor IDM mitgegeben. Schalten Sie ihn ein, wenn Prüfer direkt am Dokument kommentieren sollen. | Keine Abhängigkeit. Geringes Risiko. Siehe [Annotation Mode](annotation-mode.md). |
| **Show report** | Fügt dem Hauptmenü den Eintrag **Report** hinzu, damit Benutzer die Berichtsseite öffnen können. Schalten Sie den Schalter aus, um den Eintrag aus dem Menü zu entfernen. | Keine Abhängigkeit. Geringes Risiko. Siehe [Show Report](show-report.md). |
| **Inbound Emails** | Zeigt den Abschnitt **Inbound Emails** unter **Einstellungen → Import** (Seitenleistengruppe **Dokumentenverarbeitung**) mit der Importadresse, der Liste der erlaubten Absender und der Fehlerantwort. Schalten Sie ihn ein, bevor Sie Dokumente an die Importadresse weiterleiten. | Der Schalter selbst zeigt nur den Abschnitt; die Importadresse und die erlaubten Absender konfigurieren Sie dort. Mittleres Risiko: Er öffnet ein Postfach, über das Dokumente in Ihre Organisation gelangen; halten Sie die Liste der erlaubten Absender daher aktuell. Siehe [Inbound Emails](inbound-emails.md). |
| **Models & Labels** | Zeigt die Registerkarte **AI Models** unter **Einstellungen → Classify & Extract** (Seitenleistengruppe **Dokumentenverarbeitung**), in der eigene Modelle verwaltet werden. Schalten Sie ihn nur ein, wenn Ihre Organisation eigene Modelle trainiert oder pflegt. | Keine Abhängigkeit. Beim Ausschalten wird die Registerkarte ausgeblendet. Siehe [Models & Labels](models-and-labels.md). |
| **Document script** | Erlaubt eigene Dokumentskripte. Ist er eingeschaltet, bietet die Liste der Dokumenttypen für jeden Dokumenttyp einen Link **Scripts**, und die Validierungs- und Genehmigungsbildschirme zeigen eine Skriptprotokoll-Schaltfläche mit der Anzahl der Skriptfehler. Schalten Sie ihn nur ein, wenn Ihre Organisation Dokumentskripte verwendet. | Nur für Administratoren, die die Wirkung eines Skripts kennen. Beim Ausschalten entfallen diese Einstiegspunkte. |
| **Document scan** | Fügt dem Dashboard die Schaltfläche **Scan Document** hinzu, damit Benutzer mit einem lokalen Scanner Dokumente erstellen können. | Das Einschalten öffnet einen Abonnementdialog; die Einstellung wird nach Ihrer Bestätigung gespeichert. Die Scannersoftware muss auf dem PC des Benutzers installiert sein. Siehe [Doc Scan](doc-scan.md). |
| **Bar-Code/QR Code extraction** | Liest Barcodes und QR-Codes, während ein Dokument verarbeitet wird. Nach dem Einschalten erscheint das Feld **Select**; wählen Sie die Codetypen, die DocBits lesen soll (QR-CODE, EAN-2, EAN-5, EAN-8, EAN-13, UPC-A, UPC-E, ISBN-10, ISBN-13, COMPOSITE, I25, DATABAR, DATABAR-EXP, CODABAR, CODE-39, CODE-93, CODE-128, PDF-417 und SQ-CODE). | Wählen Sie nur die Codetypen, die Ihre Dokumente wirklich enthalten. Die extrahierten Werte sind die Grundlage für [Barcode Assignment](barcode-assignment.md). Siehe [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md). |
| **Custom Master Data** | Lässt Sie Ihre eigene API als Stammdatenquelle anbinden: Er schaltet den Dialog für eigene Stammdaten unter Lookup Master Data (**ERP API Data**) frei. Schalten Sie ihn ein, wenn Ihre Stammdaten nicht über eine der Standardverbindungen geliefert werden. | Braucht einen API-Endpunkt Ihres eigenen Systems. Siehe [Custom Master Data](../../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md). |
| **Tasks & Notifications** | Schaltet die Aufgabenverwaltung ein: Benutzer weisen sich gegenseitig Dokumente zu und erhalten Benachrichtigungen. Solange der Schalter eingeschaltet ist, erscheinen darunter vier weitere Zeilen: **Dashboard Tasks Count**, **Allow "All" filter for non-admins**, **Non-admin task deletion** und **Non-admin task completion**. | Das Ausschalten schaltet auch **Dashboard Tasks Count** aus. Die Optionen zum Löschen und Abschließen legen fest, was Benutzer ohne Administratorrechte mit Aufgaben tun dürfen; Administratoren sind nie eingeschränkt. **Non-admin task completion** wirkt sich auch auf den Genehmigungsablauf aus: Mit einer Einschränkung werden offene Aufgaben automatisch abgelehnt, wenn ein Dokument in der Genehmigung zur Validierung zurückgeschickt wird. Alle Optionen und ihre Standardwerte sind unter [Tasks & Notifications](tasks-and-notifications.md) erklärt. |
| **DocBits Operator** | Schaltet den DocBits Operator ein, die Browser-Automatisierung, die Aufgaben nach Anweisungen ausführt. Er erscheint dann in der Hauptnavigation. | Das Einschalten öffnet einen Abonnementdialog; die Einstellung wird nach Ihrer Bestätigung gespeichert. Siehe [DocBits Operator](../../../../advanced-functions-and-tools/docbits-operator/README.md). |
| **AI Workforce** | Schaltet die App AI Workforce ein (früherer Name: DocNet): ein KI-Team, das die Fälle bearbeitet, die Ihre Regeln übersehen. | Das Einschalten öffnet einen Abonnementdialog; die Einstellung wird nach Ihrer Bestätigung gespeichert. Solange sie ausgeschaltet ist, lassen sich die AI-Workforce-Seiten nicht öffnen. Siehe [AI Workforce](../../../../advanced-functions-and-tools/ai_workforce/README.md). |
| **Company Brain** | Schaltet Company Brain ein: Chat mit Ihren eigenen Dokumenten, mit Wissensdatenbanken, Agenten und Automatisierungen. Nach dem Einschalten erscheint Company Brain im linken Menü, und unter dem Schalter erscheint der Block **Functions**. | Wird direkt ohne Dialog gespeichert. Nur Administratoren sehen den Block **Functions**. Company Brain verarbeitet Ihre Dokumente mit KI; beziehen Sie daher Ihren Datenschutzverantwortlichen ein, bevor Sie es einschalten. Siehe [Company Brain](../../../../advanced-functions-and-tools/knowledge-assistant/README.md) und die Funktionen weiter unten. |
| **IDM ACL Updater** | Ordnet den ACL-Status von Dokumenten zu, die nach Infor IDM exportiert werden. Nach dem Einschalten können Sie eine **ION-Mapping File** hochladen und die Tabelle mit den Spalten Infor-Doctype, Old-ACL, New-ACL und Actions pflegen. **Add** öffnet den Dialog **Add IDM ACL Mapping** (IDM Document Type, Current IDM ACL status, New IDM ACL status). | Nur für den Infor-IDM-Export. Hohes Risiko: Eine falsche Zuordnung gibt exportierten Dokumenten falsche Zugriffsrechte; lassen Sie sie deshalb vom Infor-Administrator prüfen. Siehe [IDM ACL Updater](idm-acl-updater.md). |
| **Barcode Assignment** | Fügt der Validierungs-Symbolleiste eine Barcode-Schaltfläche hinzu, damit Prüfer einem Feld einen Barcode-Wert zuweisen können. | Funktioniert am besten zusammen mit **Bar-Code/QR Code extraction**. Geringes Risiko. Siehe [Barcode Assignment](barcode-assignment.md). |
| **Set Negative Sign For Credit Notes** | Bei Rechnungen mit dem Rechnungstyp **credit note** werden die Beträge negativ gemacht; wird der Typ wieder auf **invoice** geändert, sind sie wieder positiv. Schalten Sie ihn nur aus, wenn Ihr Folgesystem das Vorzeichen selbst behandelt. | Hängt von einem korrekten Rechnungstyp ab. Mittleres Risiko: Er ändert die gebuchten Beträge. Wurde die Einstellung nie gespeichert, behandelt die Verarbeitung sie als eingeschaltet, obwohl der Schalter möglicherweise als ausgeschaltet angezeigt wird. Siehe [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md). |
| **Skip Hybrid PDF XML Extraction** | Verarbeitet ZUGFeRD/Factur-X-PDFs per OCR und ignoriert die eingebettete XML-Rechnung. Das ursprüngliche PDF mit seinem XML bleibt gespeichert. Gedacht für Organisationen ohne E-Rechnungspflicht, etwa US-Organisationen. | Lassen Sie ihn in der EU und in Deutschland **aus**, wo die strukturierte E-Rechnung die rechtlich maßgebliche Rechnung ist. Siehe [Skip Hybrid PDF XML Extraction](skip-hybrid-pdf-xml-extraction.md). |

### Funktionen von Company Brain

Unter **Company Brain** lässt Sie der Block **Functions** (für Administratoren sichtbar, solange Company Brain eingeschaltet ist) wählen, welche Funktionen von Company Brain Ihre Organisation nutzt. Eine Änderung wird wirksam, nachdem Sie Company Brain erneut geöffnet haben; eine Meldung unter der Liste erinnert Sie daran. Eine Zeile mit dem Hinweis **Not available in this version.** lässt sich nicht einschalten. Eine Zeile mit dem Hinweis **Switch on "..." first.** braucht zuerst eine andere Funktion (**Skills** braucht **Code sandbox**). Lässt sich die Liste nicht laden, zeigt der Block einen Fehler mit der Schaltfläche **Try again**.

| Funktion | Was sie bewirkt |
|----------|-------------|
| **Web search** | Antworten können eine Websuche nutzen, wenn die Frage aktuelle Informationen braucht. |
| **Import from web addresses** | Webseiten über ihre Adresse zu einer Wissensdatenbank hinzufügen. |
| **Data sources** | Externe Quellen anbinden und Wissensdatenbanken synchron halten. |
| **Code sandbox** | Agenten können Code in einer isolierten Umgebung ausführen. |
| **Skills** | Agenten können wiederverwendbare Skills nutzen. Braucht die Code-Sandbox. |
| **Local browser** | Agenten können Seiten in einem Browser öffnen und lesen. |
| **Memory** | Der Assistent merkt sich Fakten aus früheren Chats. Prüfen Sie Ihre Datenschutzvorgaben, bevor Sie sie einschalten. |
| **Speech input** | Fragen per Sprache stellen. |
| **Own models** | Sprachmodelle verwenden, die Ihre Organisation selbst anbindet. Prüfen Sie, wohin die Daten gehen, bevor Sie sie einschalten. |
| **Channels** | Den Assistenten aus verbundenen Chat-Kanälen nutzen. |
| **MCP services** | Externe Werkzeugdienste für Agenten anbinden. Prüfen Sie Ihre Sicherheitsvorgaben, bevor Sie sie einschalten. |
| **Images and multimodal** | Bilder in Dokumenten und Chats verstehen. |

## BOD-Verbindungsstream (BOD Connection Stream)

Diese Karte befindet sich auf der Seite **Document Integration** und ist standardmäßig geschlossen. Das Info-Symbol neben dem Schalter sagt **Cloud only feature**: Der Stream ist das Datenfluss-Ziel für Infor-Cloud-Kunden.

| Einstellung | Beschreibung |
|---------|-------------|
| **BOD Connection Stream** | Aktiviert die BOD-Integration (Business Object Document). **Wirkung:** Das Einschalten öffnet einen Bestätigungsdialog; nach Ihrer Bestätigung wird die Verbindung als Abonnement angelegt, und DocBits erzeugt den **Stream Name**. Das Ausschalten kündigt das Stream-Abonnement. **Standard:** aus. |
| **Stream Name** | Erscheint, solange der Schalter eingeschaltet ist. Das Feld ist schreibgeschützt; kopieren Sie den Namen mit dem Kopiersymbol und tragen Sie ihn in Infor OS unter **ION → Data Flows** ein. Siehe [Stream für Cloud-Kunden](../../../../infor-integration-and-configuration/exporting-to-infor/stream-for-cloud-customers.md). |

## Analysen (Analytics)

Die Karte **Analytics** hat einen Schalter, **Use PostgreSQL for Quality Analytics**. Er legt fest, woher die Qualitätsanalysen ihre Daten lesen. Die Änderung wird sofort gespeichert, und es erscheint keine Bestätigungsmeldung. Die Texte dieser Karte werden in jeder Oberflächensprache auf Englisch angezeigt.

| | Prometheus (Schalter aus) | PostgreSQL (Schalter ein) |
|---|---|---|
| Datenhaltung | Wird bei jedem Deployment zurückgesetzt | 90 Tage aufbewahrt |
| Trendanalyse | Nein | Ja |
| Liste der schlechtesten Felder | Nein | Ja |
| Anzeige der Datenaktualität | Nein | Ja |
| Echtzeit-Aktualisierung | Sofort | Alle 15 Minuten aktualisiert |

Der Standard ist aus. Schalten Sie ihn ein, wenn Sie Trends und die Liste der Felder mit der schlechtesten Leistung möchten. Lassen Sie ihn aus, wenn Sie nur die Live-Ansicht brauchen.

## Video-Tutorial: Einstellungsübersicht und Module

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/de.mp4" %}
Einstellungsübersicht und Module in DocBits
{% endembed %}

Das Video zeigt die fünf Gruppen der Einstellungsübersicht, die Suche und die Schnellzugriffe sowie was die drei Modulseiten steuern.
