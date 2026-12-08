# Importieren

## Überblick

Mit **Import** richten Sie ein, wie Dokumente automatisch, ohne manuellen Upload, zu DocBits gelangen: von einem FTP/SFTP-Server, aus einem angebundenen Postfach oder per E-Mail an die eingehende DocBits-Adresse. Zum Erstellen einer Verbindung ist ein Administratorkonto erforderlich. Prüfen Sie die aktuelle Organisation und Umgebung, bevor Sie Verbindungsdaten eingeben.

| Wenn Ihre Dokumente ... | Verwenden Sie |
| --- | --- |
| als Dateien auf einem FTP-, FTPS- oder SFTP-Server abgelegt werden | [FTP Import](#ftp-import) |
| in einem Postfach eintreffen, das Ihnen gehört (IMAP oder Microsoft 365) | [Email Import](#email-import) |
| von freigegebenen Absendern einfach an eine DocBits-Adresse gesendet werden können | [Inbound Emails](#inbound-emails) |

<figure><img src="../../../../.gitbook/assets/import-settings-overview-de-20261109.png" alt="Importseite mit der Liste FTP Import und der Liste Email Import, jeweils mit eigener Schaltfläche New"><figcaption><p>Die Seite Import: die Liste FTP Import und die Liste Email Import, jeweils mit eigener Schaltfläche <strong>New</strong>.</p></figcaption></figure>

## Zugriff

1. Navigieren Sie zu **Einstellungen** → **Dokumentenverarbeitung** → **Importieren**.
2. Klappen Sie den gewünschten Bereich auf. **FTP Import** und **Email Import** haben jeweils eine eigene Schaltfläche **New**. Der Bereich **Inbound Emails** wird nur angezeigt, wenn die Option für eingehende E-Mails für Ihre Organisation aktiviert ist (siehe [Inbound Emails](#inbound-emails)).

## Importablauf anzeigen

Die Schaltfläche **View import flow** oben rechts öffnet **Einstellungen** → **System & Administration** → **Infrastructure** auf dem Reiter **Import channels**. Sie bietet einen schreibgeschützten Überblick über Ihre konfigurierten FTP-Ordner und E-Mail-Postfächer, einschließlich der Angabe, ob sie jeweils aktiv sind. Die Schaltfläche **Edit** dort führt Sie zurück auf diese Seite. Siehe [Infrastruktur](../../infrastructure.md#import-channels).

## FTP Import

<figure><img src="../../../../.gitbook/assets/dbdc-179-ftp-overview-en-20261030.png" alt="Tabelle FTP Import mit der Schaltfläche New und Spalten für Typ, Server, Benutzername, Port, Unterorganisation und Verzeichnis"><figcaption><p>Mit New in FTP Import fügen Sie eine Serververbindung hinzu. Bestehende Verbindungszeilen sind in diesem Beispiel unkenntlich gemacht.</p></figcaption></figure>

### Voraussetzungen

* Ein FTP-, FTPS- oder SFTP-Server, der vom Importdienst erreichbar ist.
* Die von Ihrem Administrator bereitgestellte Serveradresse, das Protokoll, der Port, der Benutzername und das Passwort.
* Ein Importverzeichnis und, falls eine Archivierung erforderlich ist, ein freigegebenes Archivverzeichnis.

### Neue Verbindung hinzufügen

Klicken Sie in **FTP Import** auf **New**. Die Verbindung wird in einem Assistenten mit drei Schritten angelegt (**Server Configuration**, **Options**, **Config**). Mit **Next** und **Back** wechseln Sie zwischen den Schritten; **Save** ist nur im letzten Schritt verfügbar. Pflichtfelder sind mit einem Sternchen markiert. Mit **Cancel** oder dem Schließen-Symbol verlassen Sie den Assistenten, ohne zu speichern.

<figure><img src="../../../../.gitbook/assets/dbdc-179-ftp-blank-form-en-20261030.png" alt="Assistent für eine neue FTP-Verbindung mit SFTP, Port 22 und Verzeichnisfeldern"><figcaption><p>Der Assistent für die FTP-Verbindung. Passwort- und API-Key-Felder sind unkenntlich gemacht; dieses Beispiel wurde nicht gespeichert.</p></figcaption></figure>

**Schritt 1: Server Configuration**

* **Type**: das Übertragungsprotokoll (**FTP**, **FTPS** oder **SFTP**). Standard: **SFTP**. Wählen Sie das Protokoll, das Ihr Serveranbieter verlangt. Reines FTP sendet Daten unverschlüsselt; verwenden Sie daher SFTP oder FTPS, sobald der Server es unterstützt.
* **Port**: Standard **22** (der übliche SFTP-Port). Ändern Sie ihn, wenn Ihr Server einen anderen Port verwendet, zum Beispiel den üblichen FTP-Port 21 oder den FTPS-Port 990. Der Assistent zeigt dazu einen **Connection Tip** an.
* **Server name**: Hostname oder Adresse des Servers.
* **Username** und **Password**: die Anmeldedaten des technischen Kontos auf dem Server. Verwenden Sie ein eigenes Konto, das nur den Importordner sehen kann.
* **Ignore certificate** (nur für **FTP** und **FTPS**): überspringt die Prüfung des Sicherheitszertifikats des Servers. Standard: aus. Schalten Sie die Option nur für einen Server mit selbstsigniertem Zertifikat ein, dem Sie vertrauen; sie hebt den Schutz vor einem gefälschten Server auf.

**Schritt 2: Options**

* **Primary Directory**: das Basisverzeichnis auf dem Server.
* **Import Directory**: der Ordner, den DocBits liest. Die Ordnerliste wird vom Server geladen und ist daher erst verfügbar, nachdem die Verbindung gespeichert wurde. Speichern Sie die Verbindung und wählen Sie den Ordner dann über **Edit**.
* **Include Subfolder Files**: liest auch Dateien in Unterordnern. Standard: aus.
* **After Import** legt fest, was mit einer Datei nach dem Import geschieht. Die beiden Optionen schließen sich gegenseitig aus:
  * **Archive after Import** verschiebt die Datei in ein **Archive directory**, das Sie auswählen. Empfohlen, weil Sie das Original jederzeit prüfen können. Ist **Include Subfolder Files** eingeschaltet, darf das Archivverzeichnis nicht innerhalb des Importordners liegen; andernfalls zeigt der Assistent einen Fehler an.
  * **Delete after Import** entfernt die Datei vom Server und zeigt eine Warnung an. Verwenden Sie die Option nur, wenn das Quellsystem eine eigene Kopie behält, denn die Datei lässt sich anschließend nicht vom Server wiederherstellen.
  * Ist keine der beiden Optionen aktiv, bleiben die Dateien, wo sie sind.
* **Document Type**: der Dokumenttyp, der importierten Dateien zugewiesen wird.
* **File name matching patterns**: begrenzt, welche Dateinamen importiert werden. Lassen Sie das Feld leer, um alle Dateien zu berücksichtigen.
* **Retry interval (min)** und **Retry duration (hours)**: wie oft DocBits eine fehlerhafte Verbindung erneut versucht und wie lange. Standardwerte: **60** Minuten und **48** Stunden. Zulässige Werte: 5 bis 1440 Minuten und 1 bis 168 Stunden. Ist die Wiederholungsdauer ohne Erfolg abgelaufen, deaktiviert DocBits die Verbindung automatisch und zeigt beim erneuten Öffnen einen Hinweis mit dem letzten Verbindungsfehler an.
* **Notification emails (comma-separated)**: Adressen, die über Verbindungsprobleme benachrichtigt werden, zum Beispiel über die automatische Deaktivierung. Ungültige Adressen werden beim Speichern abgelehnt.

**Schritt 3: Config**

* **Sub-Organizations**: ordnet importierte Dokumente einer Unterorganisation zu.
* **API Key**: der vorhandene App-Subscription-Schlüssel Ihrer Organisation. Das Augensymbol zeigt ihn an oder blendet ihn aus; **Copy** kopiert ihn in die Zwischenablage. Diese Bedienelemente erzeugen keinen neuen Schlüssel. Behandeln Sie den Schlüssel vertraulich; nehmen Sie ihn nicht in Screenshots oder Supportnachrichten auf.
* Bei einer bereits gespeicherten Verbindung bietet Schritt 3 zusätzlich **Test connection** (prüft die Anmeldung sofort) und **Import** (startet sofort einen Import; verwenden Sie die Aktion bewusst).

Klicken Sie auf **Save**, um die Verbindung zu erstellen. Wählen Sie im Menü **Actions** der gespeicherten Zeile **Activate**, wenn Importe ausgeführt werden dürfen.

### FTP Import Log

Die Protokoll-Schaltfläche neben **New** in **FTP Import** öffnet das **Import Log** für alle FTP-Verbindungen. Es listet jede Datei mit ihrem Status (**Completed**, **Failed** oder in Bearbeitung), dem erreichten Schritt, dem Dateinamen, dem Quell- und Zielpfad, der zugehörigen Verbindung (Konfiguration), dem Erstellungszeitpunkt und gegebenenfalls dem Fehler. Mit dem Statusfilter und dem Suchfeld grenzen Sie die Liste ein. Prüfen Sie die Fehlerspalte, bevor Sie einen Import wiederholen.

### Aktionen für FTP

Das Menü **Actions** der gespeicherten Verbindung bietet:

* **Test connection**: kontaktiert den konfigurierten Server, um die Verbindung zu prüfen.
* **Connection Logs**: zeigt Verbindungsversuche und Fehler.
* **Import Log**: zeigt die importierten Dateien dieser Verbindung.
* **Activate/Deactivate**: aktiviert oder stoppt die automatische Verarbeitung für diese Verbindung.
* **Edit**: ändert die Konfiguration.
* **Delete**: entfernt die Verbindung.

Testen, Aktivieren, Bearbeiten und Löschen wirken auf eine echte Verbindung. Prüfen Sie die ausgewählte Zeile und Organisation, bevor Sie diese Aktionen verwenden.

## Email Import

Ein angebundenes Postfach ist von der eingehenden DocBits-E-Mail-Adresse zu unterscheiden, die unter [Inbound Emails](#inbound-emails) beschrieben ist. Wählen Sie die Methode, die zu Ihrem Prozess passt.

Die Liste zeigt je Verbindung den Benutzernamen, die E-Mail-Adresse, die gemeinsame E-Mail-Adresse, das Protokoll, die Verschlüsselung, die Unterorganisationen, den Ordner, das Dokument-Routing, wer zuletzt geändert hat (**Updated By**) und wann (**Last Modified On**). Der Einleitungstext verlinkt auf weitere Informationen auf der DocBits-Website.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-overview-en-20261030.png" alt="Tabelle Email Import mit New, dem Importprotokoll-Symbol und Spalten zur Postfachkonfiguration"><figcaption><p>Mit New erstellen Sie eine Postfachverbindung, mit dem Protokollsymbol prüfen Sie Importe. Bestehende Verbindungszeilen und der Informationslink sind unkenntlich gemacht.</p></figcaption></figure>

{% hint style="warning" %}
**Hinweis**: Es werden nur Dokumente mit den folgenden Dateitypen importiert.
{% endhint %}

* `.pdf`
* `.tiff` / `.tif`
* `.eml`
* `.dat`
* `.xml`
* `.edi`
* `.purchaseorder`

{% hint style="info" %}
**Wie Anhänge erkannt werden**

Zusätzlich zu den oben aufgeführten Dateiendungen erkennt DocBits ein Dokument auch an seinem **tatsächlichen Dateiinhalt** (Dateisignatur) und nicht nur am Inhaltstyp, den das sendende Mailsystem angibt. Das ist bei **weitergeleiteten** Mails wichtig: Zwischengeschaltete Mailserver/Gateways kennzeichnen einen Anhang häufig mit einem allgemeinen Typ (`application/octet-stream`) statt beispielsweise mit `application/pdf` oder `application/xml`. DocBits erkennt und importiert solche Anhänge dennoch korrekt.

* **Weitergeleitete `.eml`**-Nachrichten und Outlook-Anhänge **`winmail.dat`** (TNEF) werden entpackt, und die darin enthaltenen Dokumente werden importiert.
* **XML-Kodierung:** Wird eine XML-Rechnung mit einem allgemeinen Typ (`application/octet-stream`) gekennzeichnet, erkennt DocBits sie an ihrer Deklaration `<?xml` und toleriert dabei eine vorangestellte **UTF-8**- oder **UTF-16**-Byte-Order-Mark (BOM, LE/BE) — derzeit werden nur diese BOM-Kodierungen automatisch anhand des Inhalts erkannt. Ein Anhang, der einen Dateinamen mit `.xml` behält, wird unabhängig von seiner Kodierung importiert.
* **Ignoriert:** Inline-Bilder, die in einer Mail mitgeführt werden (Signaturlogos / eingebettete Grafiken — PNG, JPG, GIF, BMP), werden stillschweigend übersprungen und **nicht** als fehlgeschlagene Importe gezählt.

Kann ein Anhang nicht importiert werden und ist für die Eingangsadresse die Option **“Reply to this email if import can not be done”** aktiviert, wird die konfigurierte Antwortadresse benachrichtigt.
{% endhint %}

### Neue IMAP-Verbindung hinzufügen

1. Klicken Sie in **Email Import** auf **New** und wählen Sie unter **Protocol** den Eintrag **IMAP**.
2. Geben Sie in **Email Server Setup** den Servernamen, den Port, die Verschlüsselung (**SSL** oder **TLS**), den Benutzernamen, die E-Mail-Adresse und das Passwort ein. Verwenden Sie die von Ihrem Mailprovider geforderten Werte; Port 993 ist der übliche Port für IMAP über SSL, muss aber zu Ihrem Anbieter passen.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-step1-en-20261030.png" alt="IMAP Email Server Setup mit Protokoll, Server, Port, Verschlüsselung, Kontozugangsdaten und Next"><figcaption><p>Füllen Sie die erforderlichen Server- und Kontofelder vor Next aus. Der Passwortbereich ist unkenntlich gemacht; in diesem Beispiel wurden keine Postfach-Zugangsdaten übermittelt.</p></figcaption></figure>

Das Kopiersymbol neben **Password** kopiert das eingegebene Passwort in die Zwischenablage. Mit **Cancel** oder dem Schließen-Symbol verlassen Sie diesen Assistenten für eine neue Verbindung, ohne sie zu speichern.

3. Klicken Sie auf **Next**, um **Options** zu öffnen. Wählen Sie, ob **Merge attached documents** oder **Block duplicate filename import** gelten soll. **Email Notification** aktiviert eine Bestätigungs-E-Mail nach dem Import; aktivieren Sie die Option nur, wenn dieses Verhalten gewünscht ist.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-options-en-20261030.png" alt="IMAP-Schritt Options mit Zusammenführen von Anhängen, Filterung doppelter Dateinamen, E-Mail-Benachrichtigung, Back und Next"><figcaption><p>Options trennt das Importverhalten von der E-Mail-Benachrichtigung. In diesem ungespeicherten Beispiel sind beide Kontrollkästchen und der Benachrichtigungsschalter ausgeschaltet.</p></figcaption></figure>

4. Klicken Sie auf **Next**, um **Config** zu öffnen. Wählen Sie die erforderlichen **Sub-Organizations**, prüfen Sie den vorhandenen **API Key**, legen Sie den Empfänger für Importfehler fest und kontrollieren Sie **Document Routing**. Klappen Sie **Advanced Settings** nur auf, wenn der Prozess zusätzliche Optionen benötigt.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-config-en-20261030.png" alt="IMAP-Schritt Config mit Organisation, unkenntlich gemachtem API Key, Fehlerbenachrichtigungen, Document Routing, Advanced Settings und Save"><figcaption><p>Config bündelt die Organisationszuordnung, den vorhandenen Schlüssel, Fehlerbenachrichtigungen und das Routing. Der Schlüssel ist unkenntlich gemacht, und Save wurde nicht verwendet.</p></figcaption></figure>

In **Config** zeigt oder verbirgt das Augensymbol den vorhandenen **API Key**, und **Copy** kopiert ihn in die Zwischenablage. Keines der beiden Bedienelemente erzeugt einen neuen Schlüssel.

5. Klicken Sie auf **Save**, wenn die Konfiguration fertig ist. Verwenden Sie anschließend **Activate** im Menü **Actions** der gespeicherten Verbindung, um die automatische Verarbeitung zu starten.

Bei einer gespeicherten IMAP-Verbindung bietet **Edit** Optionen für Ordner und die Behandlung nach dem Import. Wählen Sie den Quellordner und den Zielordner für verschobene E-Mails erst, nachdem die Verbindung erstellt wurde und die verfügbaren Ordner geladen werden können.

### Aktionen für IMAP

Das Menü **Actions** der gespeicherten Verbindung bietet **Test Connection**, **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** und **Delete**. Der Verbindungstest kontaktiert das konfigurierte Postfach; die Aktivierung schaltet die Verarbeitung ein. Prüfen Sie die Protokolle, bevor Sie einen fehlgeschlagenen Import wiederholen.

### Neue OAuth Office365-Verbindung hinzufügen

1. Klicken Sie in **Email Import** auf **New** und wählen Sie unter **Protocol** den Eintrag **OAuth Office365**. Für eine vom Administrator verwaltete Tenant-Anwendung wählen Sie **OAuth Office365 - Tenant** und beachten [O365 Tenant](o365-tenant.md).
2. Prüfen Sie **Document Routing** vor der Authentifizierung.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-oauth-before-authentication-en-20261030.png" alt="OAuth Office365-Einrichtung mit Document Routing und der Schaltfläche Authenticate vor der Microsoft-Authentifizierung"><figcaption><p>Wählen Sie die Route vor Authenticate. Diese Ansicht zeigt den Zustand vor der Anmeldung; es wurde keine Microsoft-Authentifizierung gestartet.</p></figcaption></figure>

3. Klicken Sie auf **Authenticate**, wenn die Postfachverbindung freigegeben ist. Schließen Sie die Microsoft-Anmeldung per Gerätecode mit dem von DocBits angezeigten Code ab, kehren Sie zurück und wählen Sie **Finish Authentication**.
4. Prüfen Sie nach der Authentifizierung die für die Verbindung angebotenen Optionen zu Organisation, Ordner, freigegebenem Postfach, Zielordner und Fehlerbenachrichtigung. Verwenden Sie **Next**, um zu **Config** zu wechseln, sobald es verfügbar ist, und speichern Sie dann die gewünschten Einstellungen.
5. Aktivieren Sie die gespeicherte Verbindung, wenn automatische Importe laufen sollen. **Import** startet, sofern für eine gespeicherte Verbindung angeboten, einen tatsächlichen Import; verwenden Sie diese Aktion bewusst.

### Aktionen für OAuth Office365

Das Menü **Actions** der gespeicherten Verbindung bietet **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** und **Delete**. Das Deaktivieren stoppt die automatische Verarbeitung; das Löschen entfernt die Konfiguration.

### Import Log

Mit dem Protokollsymbol oben rechts in **Email Import** prüfen Sie Importe über alle konfigurierten Postfachverbindungen. Für eine einzelne Verbindung verwenden Sie die Aktion **Import Log** in der gespeicherten Zeile. Prüfen Sie Betreff, Absender, Status und die verfügbaren Fehlerdetails, bevor Sie über eine Wiederholung entscheiden.

## Inbound Emails

Inbound Emails ist der einfachste Weg, Dokumente zu empfangen: Jede Organisation hat ihre eigene DocBits-Empfangsadresse, und jeder von Ihnen freigegebene Absender kann Dokumente dorthin senden. Ein Postfach-Login ist nicht nötig. Das ist von den oben beschriebenen Postfachverbindungen zu unterscheiden.

Der Bereich **Inbound Emails** wird nur angezeigt, wenn die Option für eingehende E-Mails für Ihre Organisation eingeschaltet ist. Ein Administrator kann sie in den Moduleinstellungen der Organisation (**Document Integration**) aktivieren; sehen Sie den Bereich nicht, fragen Sie Ihren Administrator oder den DocBits-Support.

* **Info / E-Mail**: die Empfangsadresse der aktuellen Organisation und Umgebung. Das Kopiersymbol kopiert sie. Verwenden Sie genau die hier angezeigte Adresse.
* **Senders**: schalten Sie ein, um die Adresse auf freigegebene Absender zu beschränken. Mails von einem nicht freigegebenen Absender werden abgelehnt und erscheinen als Fehler im Protokoll. Mit **Add new** tragen Sie einen weiteren freigegebenen Absender ein und weisen ihm optional eine Unterorganisation zu. Eine Zeile entfernen Sie mit ihrer Löschen-Schaltfläche.
* **Receiver**: schalten Sie ein, um für diese Organisation eine Empfängeradresse einzutragen. Das Adressfeld darf nicht leer sein, solange der Schalter eingeschaltet ist.
* **Notify sender** und **Notify sender on receipt**: Schalter für automatische Nachrichten an den Absender (der zweite bei Eingang der Mail). Beide sind in einer neuen Einrichtung ausgeschaltet; schalten Sie sie nur ein, wenn Absender automatische Mails erhalten sollen.
* **Notify error recipients**: Ist der Schalter eingeschaltet, tragen Sie die Adressen ein, die über fehlgeschlagene Importe informiert werden.
* **Save** speichert die Konfiguration. Das bloße Hinzufügen einer Zeile oder das Ändern eines Schalters speichert sie nicht. **Logs** öffnet das Protokoll der eingehenden E-Mails.

Im Protokoll zeigt **Errors** nur fehlgeschlagene Nachrichten, **Inbound** und **Outbound** wählen die Nachrichtenrichtung, und das Suchfeld grenzt die Liste ein. Klappen Sie eine Zeile über das Pfeilsymbol auf, um jeden Anhang mit seinem Status, dem erstellten Dokument und dem Grund eines Fehlers zu sehen. Das Kopiersymbol neben der Trace-ID kopiert diese ID für die Fehlersuche. **Original email** lädt, sofern für eine eingehende Zeile verfügbar, die ausgewählte Originalnachricht als `.eml`-Datei herunter; ein erneuter Import wird dabei nicht ausgelöst.

<figure><img src="../../../../.gitbook/assets/admin-save-en-accounting-email-v1.png" alt="Zulässiger Absender gespeichert, Benachrichtigungen ausgeschaltet"><figcaption><p>Zulässiger Absender gespeichert, Benachrichtigungen ausgeschaltet</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/admin-error-en-accounting-email-v1.png" alt="Fehlgeschlagener Import mit Anhang, Ursache und Trace"><figcaption><p>Fehlgeschlagener Import mit Anhang, Ursache und Trace</p></figcaption></figure>

## Videoanleitung: E-Mail-Postfach und Fehlersuche

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/de.mp4" %}
E-Mail-Postfach und Fehlersuche
{% endembed %}

[Mit Untertiteln und Kapiteln ansehen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/de.html)

Das Video zeigt die eingehende DocBits-Adresse (getrennt von einem angebundenen Postfach). Die wichtigsten Punkte:

* Prüfen Sie die angezeigte Empfangsadresse. Sie gehört genau zu dieser Organisation und Umgebung; verwenden Sie die dort angezeigte Adresse.
* Beschränken Sie den Posteingang auf freigegebene Absender, speichern Sie und öffnen Sie die Einstellung erneut, um zu prüfen, dass die Absenderliste erhalten geblieben ist.
* Prüfen Sie im Protokoll Betreff, Absender und Anhang, öffnen Sie dann das erstellte Dokument und vergleichen Sie Dateiname, Rechnungsnummer, Lieferant und Betrag. Ein erfolgreicher Import sagt nichts über eine Freigabe oder eine ERP-Buchung aus.
* Suchen Sie bei einer abgelehnten Nachricht im Eingangsprotokoll mit dem Fehlerfilter. Die Details nennen die Ursache (zum Beispiel einen nicht freigegebenen Absender). Prüfen Sie die Absenderliste und geben Sie bei technischen Fehlern die Trace-ID und die Fehlermeldung an den Support weiter, statt den Import mehrfach auszulösen.
