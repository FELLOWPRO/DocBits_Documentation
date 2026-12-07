# Direkter Datenbankzugriff (DB Access)

DB Access gibt Ihrer Organisation lesenden Zugriff auf ihre DocBits-Daten über eine Datenbankverbindung, sodass Sie sie mit einem Datenbank-Client wie DBeaver abfragen können. Die Zugangsdaten werden je Organisation erstellt; sie sind nicht an einen einzelnen Benutzer gebunden.

## Voraussetzungen

* Das Modul **AI Document Warehouse** erfordert ein Clickhouse-Abonnement (siehe [Modul](../README.md)). Fragen Sie Ihren DocBits-Ansprechpartner, wenn es in Ihrer Organisation nicht verfügbar ist.
* Sie benötigen Zugriff auf **Einstellungen → Dokumentenverarbeitung → Module** (Seitenleistengruppe **Dokumentenverarbeitung**).

## DB Access aktivieren und Zugangsdaten abrufen

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Module**.
2. Aktivieren Sie mit den Schaltern die benötigten Funktionen:
   * **AI Document Warehouse**: aktiviert die KI-bezogenen Warehouse-Funktionen.
   * **DB Access**: aktiviert den Datenbankzugriff für die Organisation.
3. Die Seite zeigt anschließend die Verbindungsdaten:
   * **Username**: ein eindeutiger Benutzername.
   * **Password**: Bewahren Sie es sicher auf. Kopieren Sie es sofort und halten Sie es aus gemeinsam genutzten Dokumenten heraus.
   * **Database**: der Name der Datenbank.
   * **Host**: der Hostname.
   * **Port**: der Port des Datenbankservers.
   * **SSL Mode**: Die Verbindung erfordert `sslmode=require`.
4. Mit dem Kopiersymbol neben jedem Feld übernehmen Sie den Wert in Ihren Datenbank-Client.

## Verbindung mit DBeaver

### Verbindung über den Host

1. Wählen Sie **PostgreSQL** als Verbindungstyp.
2. Tragen Sie Host, Port, Datenbank, Benutzername und Passwort ein.
3. Wählen Sie auf dem Tab **SSL** die Option **Use SSL** und setzen Sie **SSL mode** auf **require**.

### Verbindung über eine URL

Füllen Sie die URL-Felder mit den Werten von der Modulseite:

* Ersetzen Sie Host durch den angegebenen Host.
* Ersetzen Sie Port durch den angegebenen Port.
* Ersetzen Sie Database durch den angegebenen Datenbanknamen.
* Verwenden Sie den angegebenen Benutzernamen und das angegebene Passwort.

### Testen und erkunden

1. Wählen Sie **Test Connection**, um Zugangsdaten und Verbindungsdetails zu prüfen. Ist der Test erfolgreich, verbinden Sie sich.
2. Öffnen Sie in Ihrem Datenbank-Client den Bereich **Schema** oder **Tables** und prüfen Sie die verfügbaren Tabellen.

## Berechtigungen und Risiken

* Wer die Zugangsdaten besitzt, kann die Daten der Organisation über die Datenbankverbindung abfragen. Geben Sie sie nur an Personen weiter, die diese Daten sehen dürfen.
* Die Zugriffsrechte des Datenbankbenutzers (zum Beispiel ob er nur lesen darf) sind auf dieser Seite nicht beschrieben. Klären Sie sie mit dem DocBits-Support, bevor Sie die Zugangsdaten an andere weitergeben.
* Speichern Sie das Passwort nicht an ungeschützten Orten. Wenn das Passwort unbefugten Personen bekannt wird, wenden Sie sich an den Support.
