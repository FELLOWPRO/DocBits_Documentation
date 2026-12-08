---
description: Richten Sie in DocBits ein Template oder einen API-Endpunkt für benutzerdefinierte Stammdaten ein.
---

# Benutzerdefinierte Stammdaten

Mit benutzerdefinierten Stammdaten verbinden Sie DocBits mit einem Ihrer eigenen API-Endpunkte und nutzen die zurückgelieferten Daten als Stammdaten – zum Beispiel Ihre eigene Lieferanten- oder Artikeltabelle – neben den Daten, die DocBits für Sie pflegt. Klären Sie API-URL, Authentifizierungsdaten und eine Beispielantwort vorab mit Ihrem Integrationsadministrator.

## Benutzerdefinierte Stammdaten aktivieren

Benutzerdefinierte Stammdaten sind ein Modul. Zum Aktivieren gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Modul → Document Integration** und aktivieren im Abschnitt **Document type configuration** den Schalter **Custom Master Data**.

<figure><img src="../../.gitbook/assets/site-extra-modules-document-integration-de.png" alt="Seite Modul, Abschnitt Document Integration mit dem Schalter Custom Master Data im Bereich Document type configuration"><figcaption><p>Der Schalter Custom Master Data im Bereich Document type configuration von Document Integration</p></figcaption></figure>

Weitere Informationen zu Modulen finden Sie unter [Modul](../../administration-and-setup/settings/document-processing/module/README.md).

## Den Dialog Benutzerdefinierte Stammdaten öffnen

Sobald das Modul aktiv ist, gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Stammdaten**. Klicken Sie in der Liste der Stammdatengruppen links auf das Symbol **Einstellungen** (Zahnrad) neben **ERP-API-Daten**, um den Dialog **Benutzerdefinierte Stammdaten** zu öffnen. Das Pluszeichen neben **Importiert** dient dem CSV-Upload, nicht den API-Endpunkten.

<figure><img src="../../.gitbook/assets/master-data-overview-20261207-de.png" alt="Stammdatenseite mit der Liste der Stammdatengruppen auf der linken Seite"><figcaption><p>Stammdaten – das Zahnradsymbol neben ERP-API-Daten öffnet den Dialog Benutzerdefinierte Stammdaten</p></figcaption></figure>

Der Dialog listet Ihre benutzerdefinierten Stammdatentabellen mit **Name**, **Mode**, **Methode** und **Körpertyp** auf und bietet zwei Möglichkeiten, eine neue hinzuzufügen:

- **Vorlage erstellen** – definieren Sie eine wiederverwendbare Voreinstellung, die Sie beim Anlegen von Endpunkten auswählen können.
- **Endpunkt erstellen** – verbinden Sie eine Stammdatentabelle, die DocBits aus Ihrer API befüllt.

<figure><img src="../../.gitbook/assets/custom-master-data-dialog-20261207-de.png" alt="Dialog Benutzerdefinierte Stammdaten mit den Schaltflächen Vorlage erstellen und Endpunkt erstellen und der Liste der vorhandenen Endpunkte"><figcaption><p>Der Dialog Benutzerdefinierte Stammdaten mit Vorlage erstellen und Endpunkt erstellen</p></figcaption></figure>

Jede vorhandene Verbindung hat vier Zeilenaktionen:

* **Edit** öffnet die Endpunkt-Konfiguration.
* **Trigger Endpoint** führt den API-Aufruf sofort aus, statt auf die nächste automatische Abfrage zu warten.
* **Clear data** löscht alle Datensätze des Datenbestands, auch Datensätze aus anderen Quellen wie einem CSV-Upload. Die Endpunkt-Konfiguration bleibt erhalten, sodass Sie ihn erneut auslösen können; bis dahin liefern Abfragen, die den Datenbestand verwenden, keine Ergebnisse.
* **Delete** entfernt die Verbindung aus DocBits. Die Datenquelle auf Ihrer Seite bleibt unverändert.

## Ein Template erstellen

Klicken Sie auf **Vorlage erstellen**, um eine Voreinstellung zu definieren, die Sie für mehrere Endpunkte wiederverwenden können. Templates verwalten Sie auf der Seite **Create Preset** (**Einstellungen → Stammdaten → Create Preset**).

Der erste Schritt ist **Select Preset**: Wählen Sie, ob die Voreinstellung die **ION API**-Datei Ihrer Organisation oder **OAUTH2** verwenden soll. Bei ION API laden Sie im nächsten Bildschirm die ION-API-JSON-Datei Ihrer Organisation hoch; bei OAUTH2 geben Sie die Zugangsdaten beim Konfigurieren der Voreinstellung ein.

<figure><img src="../../.gitbook/assets/DocBits_CMD_7.png" alt="Seite Create Preset mit dem Schritt Select Preset und den Optionen ION API und OAUTH2" width="375"><figcaption><p>Create Preset – Select Preset: ION API oder OAUTH2</p></figcaption></figure>

Im Schritt **Configure Preset** vergeben Sie einen Namen ohne Leerzeichen, wählen den Body-Typ und die Anfragemethode und geben die Basis-URL sowie die URL des API-Aufrufs ein. Die übrigen Tabs beschreiben den Aufruf selbst:

- **Params** – Abfrageparameter als Schlüssel-Wert-Paare.
- **Headers** – HTTP-Header-Felder als Schlüssel-Wert-Paare.
- **Authorization** – der Authentifizierungstyp und seine JSON-Daten; das Upload-Feld akzeptiert eine JSON-Datei zur Authentifizierung.
- **Body** – der Anfragetext, der bei Methoden gesendet wird, die einen verwenden.

Fahren Sie mit **Select Tabledata Path** und **Create Table with Response** fort, wie unten für einen Endpunkt beschrieben, und schließen Sie mit **Done** ab. Die gespeicherte Voreinstellung erscheint anschließend im Schritt **Select Preset** des Endpunkt-Assistenten.

## Einen Endpunkt erstellen

Klicken Sie auf **Endpunkt erstellen**, um eine Stammdatentabelle zu verbinden. Der Assistent hat vier Schritte.

### Schritt 1 – Select Preset

Wählen Sie den Ausgangspunkt: **Blank**, um alles selbst zu konfigurieren, **ION API**, um die Authentifizierung aus der ION-API-Datei Ihrer Organisation vorzubelegen, **OAUTH2**, um die OAuth2-Authentifizierung vorzubelegen, oder eines Ihrer gespeicherten Templates.

<figure><img src="../../.gitbook/assets/DocBits_CMD_10.png" alt="Seite Create mit dem Schritt Select Preset und den Optionen Blank, ION API, OAuth2 und gespeicherte Templates" width="375"><figcaption><p>Create Endpoint – Select Preset: Blank, ION API, OAuth2 oder ein gespeichertes Template</p></figcaption></figure>

### Schritt 2 – Configure API Endpoint

Geben Sie einen **Endpoint Name** ohne Leerzeichen ein; dieser Name wird zum Namen Ihrer Stammdatentabelle.

Aktivieren Sie **Dynamic Lookup Population Based on Document Fields**, wenn die Abfrage vom verarbeiteten Dokument abhängen soll. DocBits füllt dann Platzhalter im API-Aufruf – in der URL, in den Abfrageparametern oder in den Headern – mit Werten aus dem aktuellen Dokument, sodass der Aufruf Daten liefern kann, die zu diesem Dokument passen.

Wählen Sie **Body Type** und **Method** des Aufrufs und geben Sie die **Base URL** ein. Die Tabs darunter beschreiben den Aufruf:

- **Params** – Abfrageparameter als Schlüssel-Wert-Paare; bei dynamischer Befüllung können die Werte aus Dokumentfeldern stammen.
- **Headers** – HTTP-Header-Felder als Schlüssel-Wert-Paare, hinzugefügt mit **Add New**.
- **Authorization** – der Authentifizierungstyp und seine JSON-Daten. Die verfügbaren Typen hängen von der gewählten Voreinstellung ab.
- **Body** – der Anfragetext für Methoden, die einen senden. **Beautify** formatiert das JSON für bessere Lesbarkeit.

<figure><img src="../../.gitbook/assets/DocBits_CMD_8.png" alt="Schritt Configure API Endpoint mit Endpoint Name, Dynamic Lookup Population Based on Document Fields, Body Type, Method, Base URL und den Tabs Params, Headers, Authorization und Body" width="375"><figcaption><p>Create Endpoint – Configure API Endpoint</p></figcaption></figure>

Mit **Continue** gelangen Sie weiter; **Back** führt zum vorherigen Schritt zurück, ohne dass Ihre Eingaben verloren gehen.

### Schritt 3 – Select Tabledata Path

Geben Sie den **JSON-Pfad** in Punktnotation des Feldes in der API-Antwort an, das die Tabellendaten enthält. Die Seite zeigt die API-Antwort neben den extrahierten Daten, damit Sie prüfen können, ob der Pfad die richtigen Einträge auswählt. Weitere Informationen zur Punktnotation finden Sie unter [Writing JSONPath expressions](https://docs.hevodata.com/sources/engg-analytics/streaming/rest-api/writing-jsonpath-expressions/).

### Schritt 4 – Create Table with Response

Ordnen Sie die Antwortwerte den Spalten zu, die Sie erstellen möchten: Geben Sie einen Namen für die Spalte und den passenden Wert aus der Antwort ein und klicken Sie auf **Add**. Mit **Test Extraction** prüfen Sie vor dem Speichern, ob DocBits die erwarteten Werte liest.

<figure><img src="../../.gitbook/assets/DocBits_CMD_9.png" alt="Zuordnung der Antwortwerte zu den Spalten der neuen Stammdatentabelle" width="375"><figcaption><p>Create Table with Response – Antwortwerte den Spalten zuordnen</p></figcaption></figure>

Klicken Sie abschließend auf **Done**, damit Ihre neue Stammdatentabelle erstellt und befüllt wird.

Hilfe zum Finden und Verwenden der Stammdaten nach der Einrichtung finden Sie unter [Stammdaten-Lookup](../../administration-and-setup/settings/document-processing/master-data-lookup.md).
