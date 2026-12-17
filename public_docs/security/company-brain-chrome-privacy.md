# Datenschutzerklärung zur Chrome-Erweiterung DocBits Company Brain

Gültig ab 17. Dezember 2026 · Version 1.2.1

Mit DocBits Company Brain können Sie in der Chrome-Seitenleiste die Wissensdatenbank Ihrer Organisation durchsuchen, Fragen stellen und Webausschnitte oder Notizen speichern. **Beim Öffnen der Seitenleiste übermittelt die Erweiterung die aktuelle Webseite nicht an DocBits.** Sie entscheiden, was Sie übernehmen. Prüfen Sie vor dem Speichern die Vorschau und den gewählten Arbeitsbereich.

## Welche Daten die Erweiterung verarbeitet

- **Anmeldung.** Wählen Sie Sandbox (Test), Prod (EU) oder Prod (US). Sie melden sich auf der DocBits-Website an. Die Erweiterung erhält Ihr Passwort nicht. Chrome gibt einen Autorisierungscode zurück, den die Erweiterung über OAuth mit PKCE gegen ein Zugriffstoken eintauscht. DocBits verarbeitet Ihr Kontoprofil, Ihre Organisationszugehörigkeiten und Berechtigungen sowie Namen und Kennungen von Arbeitsbereichen und Wissensdatenbanken. Damit zeigt die Erweiterung die für Sie freigegebenen Inhalte an.
- **Suche und Chat.** Beim Absenden übermittelt die Erweiterung Ihre Eingabe und die Auswahl von Arbeitsbereich und Wissensdatenbank an DocBits. Bei Fragen kommen die Gesprächskennung und der Antwortmodus hinzu. DocBits kann frühere Nachrichten und passende Textstellen heranziehen, um eine Antwort mit Quellen zu erstellen. Der Server kann den Chatverlauf speichern.
- **Webausschnitte.** Wenn Sie eine Aufnahme starten, liest die Erweiterung vorübergehend Titel und Adresse des aktiven Tabs und je nach Auswahl den markierten Text, einen Seitenbereich oder den Artikeltext. Sie entfernt Suchparameter und Sprungmarken aus erfassten Adressen. Titel, Pfade und Texte können weiterhin persönliche Angaben enthalten. Beim Speichern übermittelt die Erweiterung den Text der Vorschau mit Titel und gegebenenfalls angezeigter Quelle oder die gewählte URL an DocBits. Beim URL-Import ruft der DocBits-Server die Zielseite ab. Der Betreiber der Website erhält dabei den angeforderten Pfad und die Netzwerkadresse des Servers.
- **Notizen.** Beim Speichern sendet die Erweiterung Titel und Markdown-Text an die gewählte Wissensdatenbank. Personen mit Zugriff auf diese Wissensdatenbank können gespeicherte Notizen und Ausschnitte finden und lesen.
- **Tastenkombinationen.** Chrome übergibt den aufgerufenen Befehl, um die Seitenleiste zu öffnen, eine Frage zu beginnen oder einen Ausschnitt vorzubereiten. Die Erweiterung überwacht weder den Browserverlauf noch zeichnet sie Tastatureingaben auf Webseiten auf.

## Verarbeitung auf dem Gerät und bei DocBits

Der optionale Filter der Chrome-KI wählt auf Ihrem Gerät Absätze aus der Vorschau aus. Er sendet den Text dafür an keinen externen KI-Dienst. DocBits verarbeitet Suche, Indexierung und Chat serverseitig. Je nach Konfiguration Ihrer Organisation können beauftragte Anbieter für Hosting, Indexierung und KI die für diese Funktionen erforderlichen Inhalte verarbeiten. Dazu gehören Fragen, Textauszüge und Gesprächskontext.

Die Erweiterung verbindet sich über HTTPS mit den Anmelde- und API-Diensten der gewählten DocBits-Umgebung. Für Betrieb und Sicherheit erhalten diese Dienste Verbindungsdaten wie Ihre IP-Adresse und den Zeitpunkt der Anfrage. DocBits nutzt für den EU-Produktivbetrieb die Infrastruktur von DigitalOcean in Frankfurt und für den US-Produktivbetrieb in San Francisco. Verwenden Sie nur eine von Ihrer Organisation freigegebene Region und in der Sandbox nur Beispieldaten. Ihre Administration informiert Sie über die vertraglich vereinbarten Anbieter, Verarbeitungsorte und Garantien bei etwaigen Übermittlungen außerhalb des Europäischen Wirtschaftsraums.

## Speicherung und Löschung

Chrome speichert die gewählte Umgebung und die öffentliche OAuth-Client-ID lokal, bis Sie die Erweiterungsdaten löschen oder die Erweiterung entfernen. Für ausstehende Tastaturbefehle liegen Befehl, Tab- und Fensterkennung sowie Zeitpunkt vorübergehend im Sitzungsspeicher. Zugriffstoken und ungespeicherte Entwürfe hält die Erweiterung im Arbeitsspeicher. Das Schließen der Seitenleiste beendet die lokale Sitzung. Beim Abmelden fordert die Erweiterung zusätzlich den Widerruf des Tokens an.

Chats, Notizen, Ausschnitte und Suchindizes bleiben nach dem Abmelden oder Entfernen der Erweiterung auf dem Server erhalten. Ihre Organisation bestimmt die Aufbewahrung im Rahmen des DocBits-Vertrags und gesetzlicher Pflichten. Wenden Sie sich zum Löschen gespeicherter Inhalte oder Gespräche an die Administration Ihres Arbeitsbereichs. Sicherungskopien laufen nach dem jeweiligen Sicherungsplan ab. Einzelheiten zu Hosting, Protokollen und Sicherungen finden Sie unter [Datenspeicherung, Aufbewahrung und Löschung](data-storage-and-retention.md).

## Eingeschränkte Datennutzung

FELLOWPRO AG verwendet und übermittelt Nutzerdaten einschließlich der über Google-APIs erhaltenen Informationen gemäß der [Nutzerdatenrichtlinie des Chrome Web Store und ihren Vorgaben zur eingeschränkten Nutzung (Limited Use)](https://developer.chrome.com/docs/webstore/program-policies/limited-use). Wir verwenden diese Daten ausschließlich, um die beschriebenen Funktionen bereitzustellen, zu schützen und zu verbessern. Wir verkaufen keine Nutzerdaten und verwenden sie weder für Werbung noch für Bonitätsprüfungen oder Kreditvergaben. Wir geben sie nur im Rahmen der Richtlinie weiter. Beschäftigte und Dienstleister dürfen Inhalte nur mit Ihrer ausdrücklichen Zustimmung zum konkreten Zugriff, aus Sicherheitsgründen, zur Erfüllung rechtlicher Pflichten oder in aggregierter und anonymisierter Form für zulässige interne Betriebszwecke einsehen.

## Verantwortung, Rechte und Kontakt

Anbieterin der Erweiterung ist die FELLOWPRO AG, Anzinger Straße 21a, 85586 Poing, Deutschland. Ihre Organisation legt Zweck und Rechtsgrundlage für die Verarbeitung der Inhalte ihres Arbeitsbereichs fest. Soweit FELLOWPRO diese Inhalte in ihrem Auftrag verarbeitet, gilt die jeweilige Vereinbarung zur Auftragsverarbeitung. Für die eigene Kontoverwaltung und den Schutz des Zugangs stützen wir uns, soweit einschlägig, auf die Erfüllung eines Vertrags mit Ihnen und unser berechtigtes Interesse, Missbrauch zu verhindern und Zugänge zu sichern (Art. 6 Abs. 1 Buchst. b und f DSGVO).

Nach Maßgabe des geltenden Rechts können Sie Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung und Datenübertragbarkeit verlangen, der Verarbeitung widersprechen, Einwilligungen für die Zukunft widerrufen und sich bei einer Datenschutzaufsichtsbehörde beschweren. Wenden Sie sich bei Daten aus Ihrem Arbeitsbereich an Ihre Organisation. Unterstützung erhalten Sie bei [FELLOWPRO Compliance](mailto:compliance@fellowpro.com) oder unserer [Datenschutzbeauftragten](mailto:info@datenbeschuetzerin.de). Senden Sie keine Passwörter oder Zugriffstoken.
