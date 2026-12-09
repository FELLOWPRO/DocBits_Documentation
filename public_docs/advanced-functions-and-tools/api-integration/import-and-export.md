# Daten mit der DocBits API importieren und exportieren

Mit der DocBits API importieren Sie Stammdaten und rufen nach einer Benachrichtigung verarbeitete Dokumentdaten ab. Ihre Integration stellt die API-Anfragen und überträgt die Ergebnisse an das Zielsystem. Die interaktive Swagger-Dokumentation beschreibt die in Ihrer Umgebung verfügbaren Operationen.


## API-Integration mit DocBits planen <a id="admin-and-integrator-checklist"></a>

**DocBits-Administrator**

- Legen Sie Produktions- oder Testumgebung, Organisation und gegebenenfalls Suborganisation sowie Dokumenttypen und Stammdatensätze fest. Stellen Sie einen separaten Schlüssel mit den erforderlichen Rechten über einen freigegebenen sicheren Kanal bereit. Planen Sie Verantwortlichkeit, Rotation und Widerruf.
- Vereinbaren Sie Webhook-Vertrag und Empfangsadresse einschließlich Authentifizierung, Payload, Auslöser und Fehlerbehandlung. Testen Sie zuerst mit Testdaten. Konfigurieren Sie nur die für den vereinbarten Ablauf erforderliche Integration.
- Klären Sie Original- oder verarbeitete Datei und Anhänge, Zielzuordnung sowie Verantwortliche für Überwachung und Fehlerbehebung.

**Kundenseitiger Integrator**

- Speichern Sie den Schlüssel sicher, beschränken Sie seine Verwendung und protokollieren Sie keine Zugangsdaten oder Dokumentinhalte. Prüfen Sie Verbindung und Zugriff auf Organisation und Suborganisation.
- Implementieren Sie Empfänger, API-Aufrufe, Zuordnung, Zielübertragung, Dublettenbehandlung, Fehlerüberwachung und Wiederherstellung. Protokollieren Sie Dokument-IDs und Übertragungsergebnisse für den Abgleich.
- Prüfen Sie Auslöser und Payload in der Testumgebung. Testen Sie mit repräsentativen Datensätzen Upload, Status, Abruf, Dateizugriff, Stammdatenimport, Rücklesen und Zielübertragung.

![Verantwortlichkeiten bei der Einrichtung der DocBits-API-Integration](../../.gitbook/assets/api-integration-setup-de.png)

## Vorbereitung <a id="before-you-start"></a>

1. Lassen Sie sich API-Basis-URL, Swagger/OpenAPI-URL, [API-Schlüssel](../../administration-and-setup/settings/global-settings/integration/api-key-management.md) und Organisations-ID für die **Testumgebung** geben. Verwenden Sie für Webhook und API dieselbe Umgebung und Organisation.
2. Geben Sie dem Integrationskonto Zugriff auf die benötigten Dokumente und Stammdaten. Speichern Sie den Schlüssel in einem Secret Manager, nicht in Quelltext, Screenshots oder Logs.
3. Öffnen Sie Swagger, autorisieren Sie sich dort und prüfen Sie Parameter und Antworten jeder Operation. Die Beispiele verwenden den Header `X-API-KEY`. Bei Abweichungen gilt der Vertrag der bereitgestellten Swagger-Version.
4. Vereinbaren Sie Webhook-Ziel und Benachrichtigungsvertrag mit Ihrem DocBits-Kontakt: Finished-Trigger, Authentifizierung, Dokument-ID-Feld, erwartete Antwort und Fehlerbehandlung.

Die Beispiele verwenden die Umgebungsvariablen `DOCBITS_API_BASE_URL`, `DOCBITS_API_KEY`, `DOCBITS_ORG_ID` und `DOC_ID` für die empfangene Dokument-ID. Die Basis-URL enthält das umgebungsspezifische Pfadpräfix und keinen abschließenden Schrägstrich.


Produktion: Basis-URL `https://api.docbits.com/prod-api`, [Swagger](https://api.docbits.com/docs), [OpenAPI](https://api.docbits.com/prod-api/openapi.json). In Swagger unter **Authorize** den API-Schlüssel ohne `Bearer` bei `X-API-KEY` eintragen. **Try it out** aktiviert die Bearbeitung, **Execute** sendet die echte Anfrage. Die Verbindung lesend prüfen:


```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/document_type/get_document_types" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Eine erfolgreiche Antwort enthält `success: true` und ein `data`-Array der Dokumenttypen. Prüfen Sie Inhalt und Umfang; die Verbindung bestätigt nicht automatisch Zugriff auf alle Datensätze.

## API-Operationen

| Methode und Pfad | Pflichtangaben | Verwendung |
| --- | --- | --- |
| `GET /document_type/get_document_types` | Authentifizierter Schlüssel | [Dokumenttypen](#before-you-start) |
| `POST /document/process_documents` | Formular: `org_id`, `files` | [Dokument hochladen](#upload-a-document-and-check-its-status) |
| `GET /document/status/by-id/{doc_id}` | Pfad: `doc_id`; Query: `org_id` | [Status](#upload-a-document-and-check-its-status) |
| `GET /document/by-id/{doc_id}` | Pfad: `doc_id`; Query: `org_id` | [Daten abrufen](#export-receive-a-notification-and-retrieve-a-document) |
| `GET /master_data_lookup/get_dataset_types` | Authentifizierter Schlüssel | [Datensätze](#import-send-supplier-and-purchase-order-data) |
| `GET /master_data_lookup/get_dataset_fields` | Query: `dataset_name` | [Felder](#import-send-supplier-and-purchase-order-data) |
| `POST /master_data_lookup/import_data` | Formular: `data_type` und CSV in `file` oder `csv_data` | [CSV importieren](#import-send-supplier-and-purchase-order-data) |
| `GET /master_data_lookup/get_data` | Query: `data_type` | [Seitenweise lesen](#read-back-and-reconcile) |
| `GET /master_data_lookup/download_csv` | Query: `data_type`; `delimiter` setzen | [CSV herunterladen](#read-back-and-reconcile) |
| `GET /resource/document/{doc_id}/{filename}` | Pfad: `doc_id`, `filename`; Query: `token` zur Authentifizierung | [Datei abrufen](#export-receive-a-notification-and-retrieve-a-document) |

## Dokumente optional hochladen und Status prüfen <a id="upload-a-document-and-check-its-status"></a>

Ein Testdokument als Multipart mit `org_id` und `files` senden; mehrere Dateien verwenden wiederholte `files`-Felder. Optional muss `sub_org_id` zur Organisation gehören. Die Ergebnisliste je Datei auf Fehler und `doc_id` prüfen; eine ID bedeutet nicht abgeschlossene Verarbeitung. `X-Idempotency-Key` schützt bei Wiederholungen nur bestmöglich und fail-open, nicht genau einmal. Unklare Ergebnisse vor erneutem Senden prüfen. Status abfragen:


```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/document/process_documents" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "org_id=$DOCBITS_ORG_ID" \
  -F "files=@invoice.pdf;type=application/pdf"
```


```bash
curl --fail-with-body --get \
  "$DOCBITS_API_BASE_URL/document/status/by-id/$DOC_ID" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Eine gekürzte erfolgreiche Antwort sieht so aus; Status und Dateiname sind dokumentabhängig:


```json
{"success": true, "status": "<status>", "name": "<filename>", "is_locked": false}
```

Bei einem fehlenden Dokument kann die Antwort `{"success": false, "message": "No record found"}` lauten.

Auch HTTP 200 kann `success: false` enthalten. In vereinbartem Abstand abfragen, bei Fehler oder Zeitüberschreitung eskalieren. Finished nicht als Empfangsbestätigung setzen.

## Export: Benachrichtigung empfangen und Dokument abrufen <a id="export-receive-a-notification-and-retrieve-a-document"></a>

![Ablauf von Webhook-Benachrichtigung und Dokumentabruf](../../.gitbook/assets/api-integration-export-de.png)

### Webhook-Verträge unterscheiden

Ein konfigurierter Export-Webhook kann transformierte Dokumentdaten als JSON während des Exports senden, bevor der endgültige Finished-Status erreicht ist. Empfang unverzüglich bestätigen und die Verarbeitung asynchron einreihen; synchrones Warten auf Finished kann den Export blockieren. Eine separate Finished-Benachrichtigung mit ID erfordert einen ausdrücklich vereinbarten Trigger und Payload. `POST /export-configurations/webhook` ist ein eigener Administrationsvertrag; Schema und Rechte in Swagger prüfen.


Die Benachrichtigung signalisiert Ihrer Integration, das Dokument abzurufen. Konfigurieren Sie den vereinbarten Webhook für abgeschlossene Dokumente und verwenden Sie die übermittelte Dokument-ID. JSON-Struktur und Zustellverhalten müssen für Ihre Einrichtung bestätigt werden; setzen Sie nicht voraus, dass die Benachrichtigung Daten oder Datei enthält.

1. Empfangen und authentifizieren Sie die Benachrichtigung gemäß Vereinbarung. Protokollieren Sie die Dokument-ID zum Ereignis.
2. Rufen Sie das Dokument mit ID und Organisations-ID ab. Kodieren Sie Parameterwerte bei programmatisch erzeugten Anfragen URL-sicher:

```bash
curl --fail-with-body --get \
  "$DOCBITS_API_BASE_URL/document/by-id/$DOC_ID" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

3. Vergleichen Sie Antwort, extrahierte Kopffelder, Tabellen, Dokumenttyp und Status mit DocBits. Exportieren Sie nur bei erwartetem Finished-Status; untersuchen Sie Abweichungen. Ordnen Sie die benötigten Felder zu. Prüfen Sie den Antwortinhalt auf Fehler, einschließlich `success: false` bei HTTP 200: Ein HTTP-Erfolg belegt keine erfolgreiche Zielübertragung.
4. Für den Dateizugriff: `GET /resource/document/{doc_id}/{filename}` validiert `token` als Queryparameter mit demselben Validator wie die API-Key-Headerauthentifizierung; der Header allein wird hier nicht gelesen. Akzeptiertes Token und exakten Dateinamen mit DocBits klären. `DOCBITS_FILE_TOKEN` setzen und `DOCBITS_FILENAME` als Umgebungsvariable exportieren. Klären Sie Original, verarbeitete Datei und erforderliche Anhänge. Query-Zugangsdaten aus Prozessargumenten, Proxy-Logs, Browserverlauf und Monitoring schützen; zurückgegebenen Inhalt prüfen, da alternative Dateipfade möglich sind.


   ```bash
   ENCODED_FILENAME=$(python3 -c 'import os, urllib.parse; print(urllib.parse.quote(os.environ["DOCBITS_FILENAME"], safe=""))')
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/resource/document/$DOC_ID/$ENCODED_FILENAME" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     --data-urlencode "token=$DOCBITS_FILE_TOKEN" \
     --data-urlencode "download=true" \
     --output downloaded-document
   ```


5. Übertragen Sie Daten und Datei und protokollieren Sie das Ergebnis zur Dokument-ID. Behandeln Sie doppelte Benachrichtigungen und prüfen Sie vor einer Wiederholung, ob das Ziel das Dokument bereits enthält.

Testen Sie ein abgeschlossenes Dokument Ende zu Ende und vergleichen Sie ID und Werte in DocBits, Webhook, API-Antwort und Ziel. Testen Sie auch fehlende oder nicht freigegebene Dokumente, vorübergehende Zielfehler und doppelte Benachrichtigungen. Vereinbaren Sie Erkennung und Wiederherstellung fehlgeschlagener oder ausgebliebener Benachrichtigungen; eine bestimmte Retry-Strategie ist nicht vorausgesetzt.

## Import: Lieferanten und Bestellungen senden <a id="import-send-supplier-and-purchase-order-data"></a>

![Stammdatenimport und Überprüfung](../../.gitbook/assets/api-integration-import-de.png)


Der Stammdatenimport verarbeitet CSV als Multipart-Formular. Das aufrufende System liefert die Daten; DocBits holt sie in diesem Ablauf nicht selbst ab. Die Organisation ergibt sich aus dem authentifizierten API-Schlüssel; optional wählt `sub_org_id` eine zulässige Suborganisation. Prüfen Sie `POST /master_data_lookup/import_data` und die unterstützten Typen in Swagger.

| Formularfeld | Bedeutung |
| --- | --- |
| `data_type` | `supplier` oder `purchase_order` auswählen. |
| `file` | CSV-Datei; `csv_data` leer lassen, da ein nicht leerer Wert Vorrang hat. |
| `delimiter` | CSV-Trennzeichen `,` oder `;`, passend zur Datei setzen. |
| `replace_all` | Standard `false`. `true` löscht vor dem Import bestehende Daten des gewählten Typs; bei Lieferanten und Bestellungen können bestehende Organisationsdaten betroffen sein. Nicht für inkrementellen Import verwenden. |
| `on_conflict` | Standard `REPLACE`; `IGNORE` überspringt vorhandene Datensätze, soweit unterstützt. Es verhindert keine Löschung durch `replace_all=true`. Verhalten der eingesetzten Version prüfen. |
| `sub_org_id` | Optionale Suborganisation; Umfang und Zugriff mit dem Administrator klären. |

### Datensätze und Felder ermitteln

Datensätze und verfügbare Felder zuerst prüfen; bei Bedarf `sub_org_id` bei den GET-Anfragen URL-kodiert und beim Import als Formularfeld hinzufügen:


```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_types" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_fields" \
  --data-urlencode "dataset_name=supplier" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

### Lieferanten und Bestellungen zuordnen <a id="design-the-supplier-and-order-feed"></a>

Lieferanten vor Bestellungen laden. Stabile Quellkennungen auf `supplier_number` und den Bestellwert `supplier_id` abbilden und die Beziehung mit DocBits bestätigen; sie ist nicht automatisch garantiert. `customer_number`, `supplier_name`, `purchase_order_number`, `line_number`, `item_id`, `quantity`, `unit_of_measure` und `unit_price` sowie Einheiten und Dezimalwerte abstimmen. Für jede Bestellung eine stabile Nummer und je Position eine eigene stabile Nummer verwenden.

| Quellwert | Lieferanten-CSV | Bestell-CSV | Prüfung |
| --- | --- | --- | --- |
| Lieferantenkennung | `supplier_number` | `supplier_id` | Beziehung vor dem Bestellimport in DocBits bestätigen. |
| Lieferantenname | `supplier_name` | `supplier_name` | Namen dem identifizierten Lieferanten entsprechend halten. |
| Firmen-/Kundenkennung | `customer_number` | Gemäß Zuordnung | Organisation und Firmenumfang konsistent halten. |
| Bestellkennung | — | `purchase_order_number` | Stabilen Wert für jede Position wiederholen. |
| Positionskennung | — | `line_number` | Stabile, eindeutige Kennung je Position verwenden. |
| Artikel, Menge, Einheit, Preis | — | `item_id`, `quantity`, `unit_of_measure`, `unit_price` | Einheiten und Dezimalwerte zuordnen und Matching prüfen. |

Anfangsladung in kleinen kontrollierten Batches testen. Für Änderungen `replace_all=false` wählen. `REPLACE` ist kein PATCH: ausgelassene Felder können vorhandene Werte leeren; vollständige vereinbarte Datensätze senden. Später ausgelassene Bestellpositionen werden nicht automatisch gelöscht. Für entfernte oder geschlossene Positionen einen eigenen Ablauf vereinbaren. `replace_all=true` löscht vor dem Laden auch bei `IGNORE`.

Beginnen Sie mit einer kleinen freigegebenen Testdatei `suppliers.csv` und ersetzen Sie fiktive Werte durch geeignete Testdaten:

```csv
customer_number,supplier_number,supplier_name,country_code
TEST-CUSTOMER,SUP-001,Example Supplier,DE
```

Inkrementell senden:

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=supplier" \
  -F "file=@suppliers.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

Jede Bestellzeile bildet eine Position ab. Die erste Zeile liefert die Kopfdaten; Bestellnummer und Kopfdaten konsistent wiederholen. Die folgenden Werte sind Beispiele:

Speichern Sie die folgende separate Bestelldatei als `purchase-orders.csv`.

```csv
purchase_order_number,supplier_id,supplier_name,line_number,item_id,description,quantity,unit_of_measure,unit_price,currency
PO-001,SUP-001,Example Supplier,10,ITEM-001,Example item,2,EA,12.50,EUR
PO-001,SUP-001,Example Supplier,20,ITEM-002,Second item,1,EA,5.00,EUR
```

Bestellung importieren:


```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=purchase_order" \
  -F "file=@purchase-orders.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

Bei einer neuen Bestellung mit zwei Positionen zählt der Import Kopf und beide Positionen als drei eingefügte Datensätze. Die Zähler stehen als Text in der Erfolgsmeldung, nicht als separate numerische Felder. Antwort und Datensätze einzeln prüfen.

Prüfen Sie die [CSV-Feldreferenz](../importing-supplier-and-purchase-order-data-into-docbits-from-csv-files.md) und vereinbaren Sie die vollständige Zuordnung, insbesondere Lieferanten- und Positionskennungen, Einheiten und Status. Kontrollieren Sie Kopf und jede Position in DocBits vor der Automatisierung.

Prüfen Sie HTTP-Status und Antwortinhalt einschließlich Erfolgsflag, Fehlern und Einfüge-/Aktualisierungszahlen. Kontrollieren Sie Lieferant beziehungsweise Bestellung und Positionen in DocBits und wiederholen Sie einen kontrollierten Import zur Prüfung des Konfliktverhaltens. Bewahren Sie Quellkennungen auf und vergleichen Sie die Zahlen. Planen Sie weitere Importe erst nach Prüfung von Zuordnung und Aktualisierung.

## Zurücklesen und abgleichen <a id="read-back-and-reconcile"></a>

Mit `skip` und `limit` alle relevanten Seiten lesen, IDs und Felder in derselben Organisation/Suborganisation abgleichen; Stammdatenabfragen können gecacht sein. `purchase_order` prüft Bestellungen:


Erhöhen Sie `skip` bei jedem weiteren Abruf um die Seitengröße `limit`, bis alle relevanten Seiten geprüft sind.

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_data" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "skip=0" \
  --data-urlencode "limit=10" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Ein CSV-Snapshot kann so geladen werden. Die geprüfte Implementierung begrenzt ihn auf 100.000 Datensätze; für größere Abgleiche paginiertes `get_data` verwenden:


```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/download_csv" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "delimiter=," \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  --output suppliers-export.csv
```

## Fehlerbehebung <a id="troubleshooting"></a>

| Symptom | Prüfung |
| --- | --- |
| Authentifizierung oder Zugriff | Basis-URL, Umgebung, Schlüssel, Organisation und Berechtigungen; Authentifizierung in Swagger prüfen. |
| Dokument nicht gefunden | Benachrichtigungs-ID, Organisation, Umgebung und Dokumentzugriff prüfen. |
| CSV abgelehnt oder nur eine Spalte | Kodierung, Header und Trennzeichen prüfen; `csv_data` beim Dateiupload leer lassen. |
| Import akzeptiert, Daten fehlen oder sind unerwartet | Antwort, Zahlen, Organisation/Suborganisation, Zuordnung und Konflikteinstellung sowie Datensätze in DocBits prüfen. |
| Benachrichtigung empfangen, Ziel leer | Über Dokument-ID zuordnen und Abruf, Mapping und Zielübertragung getrennt prüfen. |

Für Support nennen Sie Umgebung, Operation, Zeitpunkt, Dokument- oder Batch-ID und eine bereinigte Fehlermeldung. Teilen Sie keine Schlüssel oder ungeschwärzten sensiblen Dokumentdaten. Implementierung und Unterstützung richten sich nach dem vereinbarten Leistungsumfang.

## Prüfumfang

Routen und Parameter wurden gegen Produktions-OpenAPI und Implementierung geprüft. Die Beispiele wurden nicht mit Kunden-Live-Zugangsdaten ausgeführt; Zugang, Rechte, Webhook und Dateiauswahl in der Testumgebung prüfen.
