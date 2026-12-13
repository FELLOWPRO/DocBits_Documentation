# Importieren

## Überblick

Mit **Import** richten Sie ein, wie Dokumente automatisch, ohne manuellen Upload, zu DocBits gelangen: von einem FTP/SFTP-Server, aus einem angebundenen Postfach oder per E-Mail an die eingehende DocBits-Adresse. Zum Erstellen einer Verbindung ist ein Administratorkonto erforderlich. Prüfen Sie die aktuelle Organisation und Umgebung, bevor Sie Verbindungsdaten eingeben.

| Wenn Ihre Dokumente ... | Verwenden Sie |
| --- | --- |
| als Dateien auf einem FTP-, FTPS- oder SFTP-Server abgelegt werden | [FTP-Import](#ftp-import) |
| in einem Postfach eintreffen, das Ihnen gehört (IMAP oder Microsoft 365) | [E-Mail-Import](#email-import) |
| von freigegebenen Absendern einfach an eine DocBits-Adresse gesendet werden können | [Eingehende E-Mails](#inbound-emails) |

<figure><img src="../../../../.gitbook/assets/import-overview-20261207-de.png" alt="Importseite mit der Schaltfläche Importfluss anzeigen, der Karte FTP-Import und der Karte E-Mail-Import, jeweils mit Neu und einer Schaltfläche für das Importprotokoll"><figcaption><p>Die Seite Import: die Karten <strong>FTP-Import</strong> und <strong>E-Mail-Import</strong>, jeweils mit <strong>Neu</strong> und einer Protokoll-Schaltfläche, sowie <strong>Importfluss anzeigen</strong> oben rechts. Server- und Postfachnamen sind durch Beispielwerte ersetzt.</p></figcaption></figure>

## Zugriff

1. Navigieren Sie zu **Einstellungen** → **Dokumentenverarbeitung** → **Import**.
2. Klappen Sie den gewünschten Bereich auf. **FTP-Import** und **E-Mail-Import** haben jeweils eine eigene Schaltfläche **Neu**. Der Bereich **Eingehende E-Mails** wird nur angezeigt, wenn die Option für eingehende E-Mails für Ihre Organisation aktiviert ist (siehe [Eingehende E-Mails](#inbound-emails)).

## Importablauf anzeigen

Die Schaltfläche **Importfluss anzeigen** oben rechts öffnet **Einstellungen** → **Organisation & Zugang** → **Infrastruktur** auf dem Reiter **Import channels**. Sie bietet einen schreibgeschützten Überblick über Ihre konfigurierten FTP-Ordner und E-Mail-Postfächer, einschließlich der Angabe, ob sie jeweils aktiv sind. Die Schaltfläche **Edit** dort führt Sie zurück auf diese Seite. Siehe [Infrastruktur](../../infrastructure.md#import-channels).

## FTP Import

<figure><img src="../../../../.gitbook/assets/import-ftp-list-20261207-de.png" alt="Karte FTP-Import mit den Schaltflächen Neu und Importprotokoll und den Spalten Typ, Server-URL, Benutzername, Port, Unter-Organisationen, Primäres Verzeichnis und Aktionen"><figcaption><p>Die Karte <strong>FTP-Import</strong>: <strong>Neu</strong> startet den Assistenten, die Protokoll-Schaltfläche daneben öffnet das Importprotokoll. Server und Benutzer sind Beispielwerte.</p></figcaption></figure>

### Voraussetzungen

* Ein FTP-, FTPS- oder SFTP-Server, der vom Importdienst erreichbar ist.
* Die von Ihrem Administrator bereitgestellte Serveradresse, das Protokoll, der Port, der Benutzername und das Passwort.
* Ein Importverzeichnis und, falls eine Archivierung erforderlich ist, ein freigegebenes Archivverzeichnis.

### Neue Verbindung hinzufügen

Klicken Sie in **FTP-Import** auf **Neu**. Die Verbindung wird in einem Assistenten mit drei Schritten angelegt (**Serverkonfiguration**, **Optionen**, **Konfiguration**). Mit **Weiter** und **Zurück** wechseln Sie zwischen den Schritten; **Speichern** ist nur im letzten Schritt verfügbar. Pflichtfelder sind mit einem Sternchen markiert. Mit **Abbrechen** oder dem Schließen-Symbol verlassen Sie den Assistenten, ohne zu speichern.

**Schritt 1: Serverkonfiguration**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-server-20261207-de.png" alt="Schritt 1 Serverkonfiguration des FTP-Assistenten mit Typ SFTP, Port 22, Servername, Benutzername, Passwort und dem Verbindungshinweis"><figcaption><p>Schritt 1: <strong>Serverkonfiguration</strong>. Beispielwerte; der Assistent wurde nicht gespeichert.</p></figcaption></figure>

* **Typ**: das Übertragungsprotokoll (**FTP**, **FTPS** oder **SFTP**). Standard: **SFTP**. Wählen Sie das Protokoll, das Ihr Serveranbieter verlangt. Reines FTP sendet Daten unverschlüsselt; verwenden Sie daher SFTP oder FTPS, sobald der Server es unterstützt.
* **Port**: Standard **22** (der übliche SFTP-Port). Ändern Sie ihn, wenn Ihr Server einen anderen Port verwendet, zum Beispiel den üblichen FTP-Port 21 oder den FTPS-Port 990. Der Assistent zeigt dazu einen **Verbindungshinweis** an.
* **Servername**: Hostname oder Adresse des Servers.
* **Benutzername** und **Passwort**: die Anmeldedaten des technischen Kontos auf dem Server. Verwenden Sie ein eigenes Konto, das nur den Importordner sehen kann.
* **Ignore certificate** (nur für **FTP** und **FTPS**): überspringt die Prüfung des Sicherheitszertifikats des Servers. Standard: aus. Schalten Sie die Option nur für einen Server mit selbstsigniertem Zertifikat ein, dem Sie vertrauen; sie hebt den Schutz vor einem gefälschten Server auf.

**Schritt 2: Optionen**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-options-20261207-de.png" alt="Schritt 2 Optionen des FTP-Assistenten mit Primäres Verzeichnis, Importverzeichnis, Unterordner-Dateien einbeziehen, Archivieren nach dem Import, Nach dem Import löschen, Dokumenttyp, Muster für den Abgleich von Dateinamen und erneutem Verbindungsversuch"><figcaption><p>Schritt 2: <strong>Optionen</strong> mit den Importverzeichnissen, den beiden sich ausschließenden Schaltern unter <strong>Nach dem Import</strong> und den Einstellungen für den erneuten Verbindungsversuch.</p></figcaption></figure>

* **Primäres Verzeichnis**: das Basisverzeichnis auf dem Server.
* **Importverzeichnis**: der Ordner, den DocBits liest. Die Ordnerliste wird vom Server geladen und ist daher erst verfügbar, nachdem die Verbindung gespeichert wurde. Speichern Sie die Verbindung und wählen Sie den Ordner dann über **Edit**.
* **Unterordner-Dateien einbeziehen**: liest auch Dateien in Unterordnern. Standard: aus.
* **Nach dem Import** legt fest, was mit einer Datei nach dem Import geschieht. Die beiden Optionen schließen sich gegenseitig aus:
  * **Archivieren nach dem Import** verschiebt die Datei in ein **Archive directory**, das Sie auswählen. Empfohlen, weil Sie das Original jederzeit prüfen können. Ist **Unterordner-Dateien einbeziehen** eingeschaltet, darf das Archivverzeichnis nicht innerhalb des Importordners liegen; andernfalls zeigt der Assistent einen Fehler an.
  * **Nach dem Import löschen** entfernt die Datei vom Server und zeigt eine Warnung an. Verwenden Sie die Option nur, wenn das Quellsystem eine eigene Kopie behält, denn die Datei lässt sich anschließend nicht vom Server wiederherstellen.
  * Ist keine der beiden Optionen aktiv, bleiben die Dateien, wo sie sind.
* **Dokumenttyp**: der Dokumenttyp, der importierten Dateien zugewiesen wird.
* **Muster für den Abgleich von Dateinamen**: begrenzt, welche Dateinamen importiert werden. Lassen Sie das Feld leer, um alle Dateien zu berücksichtigen.
* **Wiederholungsintervall (min)** und **Wiederholungsdauer (Stunden)**: wie oft DocBits eine fehlerhafte Verbindung erneut versucht und wie lange. Standardwerte: **60** Minuten und **48** Stunden. Zulässige Werte: 5 bis 1440 Minuten und 1 bis 168 Stunden. Ist die Wiederholungsdauer ohne Erfolg abgelaufen, deaktiviert DocBits die Verbindung automatisch und zeigt beim erneuten Öffnen einen Hinweis mit dem letzten Verbindungsfehler an.
* **Benachrichtigungs-E-Mails (durch Komma getrennt)**: Adressen, die über Verbindungsprobleme benachrichtigt werden, zum Beispiel über die automatische Deaktivierung. Ungültige Adressen werden beim Speichern abgelehnt.

**Schritt 3: Konfiguration**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-config-20261207-de.png" alt="Schritt 3 Konfiguration des FTP-Assistenten mit Unter-Organisationen, dem verborgenen API-Schlüssel mit Augensymbol und Kopieren, Zurück und Speichern"><figcaption><p>Schritt 3: <strong>Konfiguration</strong> mit der Unterorganisation und dem vorhandenen API-Schlüssel (verborgen).</p></figcaption></figure>

* **Unter-Organisationen**: ordnet importierte Dokumente einer Unterorganisation zu.
* **API-Schlüssel**: der vorhandene App-Subscription-Schlüssel Ihrer Organisation. Das Augensymbol zeigt ihn an oder blendet ihn aus; **Kopieren** kopiert ihn in die Zwischenablage. Diese Bedienelemente erzeugen keinen neuen Schlüssel. Behandeln Sie den Schlüssel vertraulich; nehmen Sie ihn nicht in Screenshots oder Supportnachrichten auf.
* Bei einer bereits gespeicherten Verbindung bietet Schritt 3 zusätzlich **Test connection** (prüft die Anmeldung sofort) und **Import** (startet sofort einen Import; verwenden Sie die Aktion bewusst).

Klicken Sie auf **Speichern**, um die Verbindung zu erstellen. Wählen Sie im Menü **Aktionen** der gespeicherten Zeile **Activate**, wenn Importe ausgeführt werden dürfen.

### FTP-Importprotokoll

Die Protokoll-Schaltfläche neben **Neu** in **FTP-Import** öffnet das **Importprotokoll** für alle FTP-Verbindungen. Es listet jede Datei mit ihrem Status (**Abgeschlossen**, **Fehlgeschlagen** oder in Bearbeitung), dem erreichten Schritt, dem Dateinamen, dem Quell- und Zielpfad, der zugehörigen Verbindung (Konfiguration), dem Erstellungszeitpunkt und gegebenenfalls dem Fehler. Mit dem Statusfilter und dem Suchfeld grenzen Sie die Liste ein. Prüfen Sie die Fehlerspalte, bevor Sie einen Import wiederholen.

<figure><img src="../../../../.gitbook/assets/import-ftp-log-20261207-de.png" alt="Dialog Importprotokoll des FTP-Imports mit den Filtern Alle, Abgeschlossen und Fehlgeschlagen und den Spalten Status, Schritt, Dokumentname, Quellpfad, Zielpfad, Konfiguration, Erstellt und Fehler"><figcaption><p>Das FTP-<strong>Importprotokoll</strong> mit den Filtern <strong>Alle</strong>, <strong>Abgeschlossen</strong> und <strong>Fehlgeschlagen</strong>. Ordnernamen sind durch Beispielpfade ersetzt.</p></figcaption></figure>

### Aktionen für FTP

Das Menü **Aktionen** der gespeicherten Verbindung bietet:

* **Test connection**: kontaktiert den konfigurierten Server, um die Verbindung zu prüfen.
* **Connection Logs**: zeigt Verbindungsversuche und Fehler.
* **Import Log**: zeigt die importierten Dateien dieser Verbindung.
* **Activate/Deactivate**: aktiviert oder stoppt die automatische Verarbeitung für diese Verbindung.
* **Edit**: ändert die Konfiguration.
* **Delete**: entfernt die Verbindung.

Testen, Aktivieren, Bearbeiten und Löschen wirken auf eine echte Verbindung. Prüfen Sie die ausgewählte Zeile und Organisation, bevor Sie diese Aktionen verwenden.

## Email Import

Ein angebundenes Postfach ist von der eingehenden DocBits-E-Mail-Adresse zu unterscheiden, die unter [Eingehende E-Mails](#inbound-emails) beschrieben ist. Wählen Sie die Methode, die zu Ihrem Prozess passt.

Die Liste zeigt je Verbindung den Benutzernamen, die E-Mail-Adresse, die gemeinsame E-Mail-Adresse, das Protokoll, die Verschlüsselung, die Unterorganisationen, den Ordner, das Dokument-Routing, wer zuletzt geändert hat (**Aktualisiert Von**) und wann (**Zuletzt Geändert Am**). Der Einleitungstext verlinkt auf weitere Informationen auf der DocBits-Website.

<figure><img src="../../../../.gitbook/assets/import-email-list-20261207-de.png" alt="Karte E-Mail-Import mit Neu, der Schaltfläche für das Importprotokoll und den Spalten von Benutzername bis Zuletzt Geändert Am"><figcaption><p>Die Karte <strong>E-Mail-Import</strong> mit <strong>Neu</strong>, der Protokoll-Schaltfläche und der Verbindungsliste einschließlich <strong>Aktualisiert Von</strong> und <strong>Zuletzt Geändert Am</strong>. Postfachnamen und Adressen sind Beispielwerte.</p></figcaption></figure>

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

Kann ein Anhang nicht importiert werden und ist für die Eingangsadresse die Option **„Antworten Sie auf diese E-Mail, wenn der Import nicht möglich ist.“** aktiviert, wird die konfigurierte Antwortadresse benachrichtigt.
{% endhint %}

### Neue IMAP-Verbindung hinzufügen

1. Klicken Sie in **E-Mail-Import** auf **Neu** und wählen Sie unter **Protokoll** den Eintrag **IMAP**.
2. Geben Sie in **E-Mail-Server-Einrichtung** den Servernamen, den Port, die Verschlüsselung (**SSL** oder **TLS**), den Benutzernamen, die E-Mail-Adresse und das Passwort ein. Verwenden Sie die von Ihrem Mailprovider geforderten Werte; Port 993 ist der übliche Port für IMAP über SSL, muss aber zu Ihrem Anbieter passen.

<figure><img src="../../../../.gitbook/assets/settings-email-import-wizard-20261208-de.png" alt="Erster Schritt der deutschen E-Mail-Server-Einrichtung mit Auswahl des Protokolls, Servername, Port, Verschlüsselung, Benutzername, E-Mail, Passwort und Weiter"><figcaption><p>Wählen Sie das Protokoll und füllen Sie die Server- und Anmeldefelder aus, bevor Sie auf Weiter klicken.</p></figcaption></figure>

Das Kopiersymbol neben **Passwort** kopiert das eingegebene Passwort in die Zwischenablage. Mit **Abbrechen** oder dem Schließen-Symbol verlassen Sie diesen Assistenten für eine neue Verbindung, ohne sie zu speichern.

3. Klicken Sie auf **Weiter**, um **Optionen** zu öffnen. Wählen Sie, ob **Angehängte Dokumente zusammenführen** oder **Importieren doppelter Dateinamen blockieren** gelten soll. **E-Mail-Benachrichtigung** aktiviert eine Bestätigungs-E-Mail nach dem Import; aktivieren Sie die Option nur, wenn dieses Verhalten gewünscht ist.

<figure><img src="../../../../.gitbook/assets/settings-imap-options-20261208-de.png" alt="IMAP-Schritt Optionen mit den Kontrollkästchen zum Zusammenführen angehängter Dokumente und zum Blockieren doppelter Dateinamen sowie dem Schalter E-Mail-Benachrichtigung"><figcaption><p>Wählen Sie unter Optionen, wie DocBits Anhänge verarbeitet und ob nach dem Import eine Bestätigung per E-Mail gesendet werden soll.</p></figcaption></figure>

4. Klicken Sie auf **Weiter**, um **Konfiguration** zu öffnen. Wählen Sie die erforderlichen **Unter-Organisationen**, prüfen Sie den vorhandenen **API-Schlüssel**, legen Sie den Empfänger für Importfehler fest und kontrollieren Sie **Dokumentenweiterleitung**. Klappen Sie **Erweiterte Einstellungen** nur auf, wenn der Prozess zusätzliche Optionen benötigt.

<figure><img src="../../../../.gitbook/assets/settings-imap-configuration-20261208-de.png" alt="IMAP-Schritt Konfiguration mit Unter-Organisationen, verdecktem API-Schlüssel, Fehlermeldungen, Dokumentenweiterleitung und Erweiterten Einstellungen"><figcaption><p>Unter Konfiguration wählen Sie den Geltungsbereich, den Empfänger für Fehler und das Importziel. Der API-Schlüssel ist verdeckt.</p></figcaption></figure>

In **Konfiguration** zeigt oder verbirgt das Augensymbol den vorhandenen **API-Schlüssel**, und **Kopieren** kopiert ihn in die Zwischenablage. Keines der beiden Bedienelemente erzeugt einen neuen Schlüssel.

5. Klicken Sie auf **Speichern**, wenn die Konfiguration fertig ist. Verwenden Sie anschließend **Activate** im Menü **Aktionen** der gespeicherten Verbindung, um die automatische Verarbeitung zu starten.

Bei einer gespeicherten IMAP-Verbindung bietet **Edit** Optionen für Ordner und die Behandlung nach dem Import. Wählen Sie den Quellordner und den Zielordner für verschobene E-Mails erst, nachdem die Verbindung erstellt wurde und die verfügbaren Ordner geladen werden können.

### Aktionen für IMAP

Das Menü **Aktionen** der gespeicherten Verbindung bietet **Test Connection**, **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** und **Delete**. Der Verbindungstest kontaktiert das konfigurierte Postfach; die Aktivierung schaltet die Verarbeitung ein. Prüfen Sie die Protokolle, bevor Sie einen fehlgeschlagenen Import wiederholen.

### Neue OAuth Office365-Verbindung hinzufügen

1. Klicken Sie in **E-Mail-Import** auf **Neu** und wählen Sie unter **Protokoll** den Eintrag **OAuth Office365**. Für eine vom Administrator verwaltete Tenant-Anwendung wählen Sie **OAuth Office365 - Tenant** und beachten [O365 Tenant](o365-tenant.md).
2. Prüfen Sie **Dokumentenweiterleitung** vor der Authentifizierung.

<figure><img src="../../../../.gitbook/assets/settings-o365-delegated-wizard-20261208-de.png" alt="Assistent für OAuth Office365 mit Dokumentenweiterleitung und der Schaltfläche Authentifizieren"><figcaption><p>Wählen Sie das Ziel bei Dokumentenweiterleitung, bevor Sie die Microsoft-Anmeldung über Authentifizieren starten.</p></figcaption></figure>

3. Klicken Sie auf **Authentifizieren**, wenn die Postfachverbindung freigegeben ist. Schließen Sie die Microsoft-Anmeldung per Gerätecode mit dem von DocBits angezeigten Code ab, kehren Sie zurück und wählen Sie **Finish Authentication**.
4. Prüfen Sie nach der Authentifizierung die für die Verbindung angebotenen Optionen zu Organisation, Ordner, freigegebenem Postfach, Zielordner und Fehlerbenachrichtigung. Verwenden Sie **Next**, um zu **Config** zu wechseln, sobald es verfügbar ist, und speichern Sie dann die gewünschten Einstellungen.
5. Aktivieren Sie die gespeicherte Verbindung, wenn automatische Importe laufen sollen. **Import** startet, sofern für eine gespeicherte Verbindung angeboten, einen tatsächlichen Import; verwenden Sie diese Aktion bewusst.

### Aktionen für OAuth Office365

Das Menü **Aktionen** der gespeicherten Verbindung bietet **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** und **Delete**. Das Deaktivieren stoppt die automatische Verarbeitung; das Löschen entfernt die Konfiguration.

### Import Log

Mit dem Protokollsymbol oben rechts in **E-Mail-Import** prüfen Sie Importe über alle konfigurierten Postfachverbindungen. Für eine einzelne Verbindung verwenden Sie die Aktion **Import Log** in der gespeicherten Zeile. Prüfen Sie Betreff, Absender, Status und die verfügbaren Fehlerdetails, bevor Sie über eine Wiederholung entscheiden.

## Inbound Emails

**Eingehende E-Mails** ist der einfachste Weg, Dokumente zu empfangen: Jede Organisation hat ihre eigene DocBits-Empfangsadresse, und jeder von Ihnen freigegebene Absender kann Dokumente dorthin senden. Ein Postfach-Login ist nicht nötig. Das ist von den oben beschriebenen Postfachverbindungen zu unterscheiden.

Der Bereich **Eingehende E-Mails** wird nur angezeigt, wenn die Option für eingehende E-Mails für Ihre Organisation eingeschaltet ist. Ein Administrator kann sie in den Moduleinstellungen der Organisation (**Document Integration**) aktivieren; sehen Sie den Bereich nicht, fragen Sie Ihren Administrator oder den DocBits-Support.

* **Info** / **E-Mail**: die Empfangsadresse der aktuellen Organisation und Umgebung. Das Kopiersymbol kopiert sie. Verwenden Sie genau die hier angezeigte Adresse.
* **Dokument nur aus vordefinierter(n) E-Mail(s) importieren**: schalten Sie ein, um die Adresse auf freigegebene Absender zu beschränken. Mails von einem nicht freigegebenen Absender werden abgelehnt und erscheinen als Fehler im Protokoll. Tragen Sie die Absender unter **E-Mail hier eintragen** ein; mit **hinzufügen** erscheint eine weitere Zeile, und jeder Absender kann optional einer Unterorganisation zugewiesen werden. Eine Zeile entfernen Sie mit **Löschen**.
* **Antworten Sie auf diese E-Mail, wenn der Import nicht möglich ist.**: schalten Sie ein, um für diese Organisation eine Antwortadresse einzutragen. Das Adressfeld darf nicht leer sein, solange der Schalter eingeschaltet ist.
* **Absender benachrichtigen, wenn der Import fehlschlägt** und **Absender benachrichtigen, dass die E-Mail empfangen wurde**: Schalter für automatische Nachrichten an den Absender (der zweite bei Eingang der Mail). Beide sind in einer neuen Einrichtung ausgeschaltet; schalten Sie sie nur ein, wenn Absender automatische Mails erhalten sollen.
* **Fehlermeldungen an die festgelegten E-Mail-Adressen senden**: Ist der Schalter eingeschaltet, tragen Sie die Adressen ein, die über fehlgeschlagene Importe informiert werden.
* **Speichern** speichert die Konfiguration. Das bloße Hinzufügen einer Zeile oder das Ändern eines Schalters speichert sie nicht. **Logs** öffnet das Protokoll der eingehenden E-Mails.

Im Protokoll zeigt **Fehler** nur fehlgeschlagene Nachrichten, **Eingehend** und **Ausgehend** wählen die Nachrichtenrichtung, und das Suchfeld grenzt die Liste ein. Klappen Sie eine Zeile über das Pfeilsymbol auf, um jeden Anhang mit seinem Status, dem erstellten Dokument und dem Grund eines Fehlers zu sehen. Das Kopiersymbol neben der Trace-ID kopiert diese ID für die Fehlersuche. **Original email** lädt, sofern für eine eingehende Zeile verfügbar, die ausgewählte Originalnachricht als `.eml`-Datei herunter; ein erneuter Import wird dabei nicht ausgelöst.

<figure><img src="../../../../.gitbook/assets/import-inbound-emails-20261207-de.png" alt="Karte Eingehende E-Mails mit der Empfangsadresse, dem eingeschalteten Schalter für freigegebene Absender mit einer Absenderzeile, hinzufügen und den Benachrichtigungsschaltern"><figcaption><p>Die Karte <strong>Eingehende E-Mails</strong> mit eingeschalteter Absenderbeschränkung und einem eingetragenen freigegebenen Absender. Adresse und Absender sind Beispielwerte; es wurde nichts gespeichert.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/import-inbound-log-errors-20261207-de.png" alt="Importprotokoll der eingehenden E-Mails, gefiltert mit Fehler, mit fehlgeschlagenen Zeilen, Grund und Namen der fehlgeschlagenen Dateien"><figcaption><p>Das <strong>Importprotokoll</strong> der eingehenden E-Mails mit dem Filter <strong>Fehler</strong>: Jede fehlgeschlagene Zeile zeigt den Grund und die Namen der fehlgeschlagenen Dateien.</p></figcaption></figure>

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

**Welche E-Mails werden importiert?** · [Verbindungen und Rechte](../../../../practice/50-cases.md#set-4) · Wo prüfe ich den FTP-Ordner? [Kunde · Rechnungen fehlen](../../../../practice/50-cases.md#chat-1)
