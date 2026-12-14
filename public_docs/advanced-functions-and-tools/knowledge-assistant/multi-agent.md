# Multi-Agenten im Einsatz

[Welcher Agent passt zu meiner Frage?](choose-the-right-agent.md)

[12 Praxisfälle mit mehreren Agenten](multi-agent-use-cases.md)

## Welche Nachweise fehlen für den Einsatz im Mai?

Der Einkauf hat ein Zertifikat mit Ablaufdatum. Die Qualitätssicherung hat einen Materialnachweis ohne Datum. Wer nur nach abgelaufenen Dokumenten sucht, übersieht die zweite Rückfrage. Lassen Sie beide Nachweise getrennt prüfen und geben Sie dem Team eine gemeinsame Liste für das Lieferantengespräch.

[Lernpfad und Beispieldokumente](knowledge-transfer.md)

## So arbeiten zwei Agenten an derselben Frage

1. Laden Sie im Lernpfad das Übungspaket herunter. Öffnen Sie Ordner 02. Lesen Sie P7, Z17 und Z18. Prüfen Sie im Datenblatt, ob beide Nachweise erforderlich sind.
2. Richten Sie wie im Lernpfad den persönlichen Agenten P7 Check im gründlichen Modus ein. Beschränken Sie seine Wissensbasis auf die drei Übungsdateien. Öffnen Sie einen neuen Chat und wählen Sie P7 Check aus.
3. Kopieren Sie diesen Auftrag in den Chat. Die beiden Rollen gelten nur für diesen Auftrag. Sie brauchen dafür keine zwei zusätzlichen Benutzerkonten.

> Starte zwei Unteragenten parallel mit spawn_agent. Übergib beiden nur die Übungsdaten aus diesem Auftrag. Einkauf prüft Z17, Qualität prüft Z18. P7 erfordert beide Nachweise. Z17 gilt bis 30.04.2027. Z18 enthält kein Datum. Stichtag ist der 01.05.2027. Warte auf beide Ergebnisse. Zeige je Nachweis Quelle, Befund und Rückfrage. Nur lesen. Keine Freigabe und kein Versand. Falls Delegation fehlt, melde das ausdrücklich.

<figure><img src="../../.gitbook/assets/cb-team-work-de.png" alt="Im deutschen Testlauf arbeiten Einkauf und Qualität parallel."><figcaption><p>Im deutschen Testlauf arbeiten Einkauf und Qualität parallel.</p></figcaption></figure>

Öffnen Sie die Werkzeugaufrufe. Im Test liefen zwei Aufgaben gleichzeitig. Prüfen Sie, ob beide abgeschlossen sind. Zwei Überschriften in der Antwort allein belegen keine Delegation.

Falls keine Teilaufgaben erscheinen, prüfen Sie den Modus und die Verfügbarkeit für Ihren Agenten. Sie können auch zwei getrennte Chats starten und die beiden Befunde mit Quellen selbst zusammenführen.

## Was muss das Team beim Lieferanten klären?

Z17 gilt bis zum 30. April. Am 1. Mai ist das Zertifikat abgelaufen. Der Einkauf fordert eine aktuelle Bescheinigung an. Bei Z18 fehlt das Datum. Die Qualitätssicherung fragt, für welchen Zeitraum der Nachweis gilt. Der Agent hat die Fragen vorbereitet. Der Versand und die Entscheidung bleiben beim Team.

Im zweiten deutschen Testlauf enthielt der Auftrag nur den Stichtag und die Namen der Nachweise. P7 Check fand das Ablaufdatum in Z17.pdf und ließ die Gültigkeit von Z18 offen.

<figure><img src="../../.gitbook/assets/cb-team-done-de.png" alt="Der deutsche Testlauf zeigt beide Befunde und die zugehörigen PDFs."><figcaption><p>Der deutsche Testlauf zeigt beide Befunde und die zugehörigen PDFs.</p></figcaption></figure>

Prüfen Sie die Fundstellen selbst. Im ersten Auftrag waren die Befunde bereits vorgegeben. Wiederholen Sie die Prüfung mit dem Stichtag, aber ohne Ablaufdatum und Befund. Liefert der Agent dieselben Ergebnisse aus den PDFs? Entfernen Sie anschließend Z18 aus einer separaten Übungskopie. Jetzt muss die Antwort zwischen fehlendem Dokument und fehlendem Datum unterscheiden.

## Wann lohnt sich die Aufteilung?

Für eine einzelne Frist genügt meist der Chat. Teilen Sie eine Aufgabe auf, wenn die Beteiligten unterschiedliche Belege auswerten. Prüfen Sie im Pilotversuch, wie viele offene Punkte ein Mensch nachtragen musste und wie lange die Prüfung einschließlich Quellenkontrolle dauerte.

## Weitere Fälle für Ihr Team

### Ausschreibung

Der Vertrieb liest das Leistungsverzeichnis. Die Technik prüft die geforderten Werte gegen die Datenblätter. Lassen Sie je Position die Anforderung, den belegten Wert und die Lücke nennen. Welche Frage muss der Vertrieb vor Abgabe des Angebots klären?

### Schichtwechsel

Die Instandhaltung sucht im Störungsprotokoll nach der Seriennummer. Das Ersatzteillager vergleicht Stückliste und Umbauvermerk. Steht dort ein neuer Dichtungstyp, erhält die Frühschicht beide Teilenummern und die Stelle, an der der Wechsel dokumentiert ist.

### Kanzlei

Der erste Agent erfasst die Forderungen und Vorbehalte aus dem Schreiben der Gegenseite. Der zweite vergleicht sie mit dem internen Vermerk. Nutzen Sie Ordner 04. Halten Sie das Angebot der Gegenseite und die interne Verhandlungsgrenze getrennt. Nur die zuständige Person entscheidet, was die Kanzlei nach außen gibt.

### Filialnetz

Ein Agent liest die Wartungsverträge der Standorte, der andere die Einsatzberichte. Verbinden Sie beide Listen über Standort und Anlagennummer. Wo wurde eine Anfahrt berechnet, die laut Vertrag schon im Preis enthalten ist?

### Nachfolge im Kundendienst

Lassen Sie eine erfahrene Kollegin einen schwierigen Fall schildern. Ein Agent sammelt alte Produktnamen aus dem geprüften Übergabeprotokoll. Ein zweiter sucht die Ausnahmen im Vertrag. Geben Sie die Unterlagen aus Ordner 01 einer Vertretung. Erkennt sie ohne Hilfe, warum sie erst die Seriennummer erfragen muss?

## Was soll sich Company Brain merken?

Für jede Prüfung wünschen Sie eine kurze Tabelle. Dieser Wunsch gehört in Ihr persönliches Gedächtnis. Die Gültigkeit von Z17 gehört in die freigegebene Wissensbasis. So kann eine Vertretung das Zertifikat prüfen, ohne auf Ihr Profil angewiesen zu sein.

1. Öffnen Sie Einstellungen, dann Meine Einstellungen und Mein Gedächtnis. Prüfen Sie, ob das Gedächtnis für die Organisation, den Arbeitsbereich und Sie persönlich aktiv ist. Ein Agent kann es zusätzlich ausschließen.
2. Testen Sie eine harmlose Vorliebe. Schreiben Sie im Chat „Merke dir, dass ich bei Prüfungen zuerst die offenen Fragen als Tabelle sehen möchte.“ Prüfen Sie den gespeicherten Eintrag. Bestätigen Sie Vorschläge erst, wenn sie stimmen.
3. Öffnen Sie einen neuen Chat mit demselben Konto. Fragen Sie nach den offenen Punkten zu P7. Kontrollieren Sie die Darstellung. Bearbeiten oder löschen Sie den Testeintrag danach unter Mein Gedächtnis. Eine passende Antwort allein beweist keine Speicherung.

Aktive Profilangaben und Vorlieben können jede Antwort beeinflussen. Fakten und laufende Aufgaben werden bei passenden Fragen abgerufen. Ein archivierter Eintrag kann weiterhin in der Liste stehen. Prüfen Sie bei veralteten Antworten auch die Quellen und starten Sie einen neuen Chat.

Die Administration legt fest, ob nur ausdrückliche Angaben gespeichert oder Gespräche automatisch verdichtet werden. Bei aktivierter semantischer Suche kann auch eine anders formulierte Frage passen. Je nach Einstellung beeinflussen Erinnerungen bereits die Suche und die Reihenfolge der Treffer.

<figure><img src="../../.gitbook/assets/cb-team-memo-de.png" alt="Die Verwaltung des Gedächtnisses im Testarbeitsbereich. Änderungen am Arbeitsbereich betreffen alle Mitglieder."><figcaption><p>Die Verwaltung des Gedächtnisses im Testarbeitsbereich. Änderungen am Arbeitsbereich betreffen alle Mitglieder.</p></figcaption></figure>

## Welche Quelle passt zur Aufgabe?

### Einmalige Prüfung

Hängen Sie die aktuelle Datei im Chat an. Öffnen Sie bei einem Scan die Originalseite und vergleichen Sie Zahlen und Einheiten. Bei einem Bild ohne lesbaren Text prüfen Sie, ob die Bildverarbeitung verfügbar ist. Im Chat konnten wir unter anderem PDF, DOCX, XLSX, PPTX, CSV, TXT, Markdown, HTML, JSON, XML, JPG, PNG und XMind auswählen. Prüfen Sie vor einem größeren Import ein Beispiel. Fragen Sie bei einer Mindmap nach dem Text eines Unterpunkts und seinem übergeordneten Thema. Vergleichen Sie beides mit dem Original.

### Gemeinsames Wissen

Speichern Sie freigegebene Fassungen als PDF oder Word in einer Wissensbasis. Halten Sie Original und Nachtrag getrennt. Nutzen Sie eine FAQ für wiederkehrende, redaktionell geprüfte Antworten.

### Tabellen

Bei Excel oder CSV beschreiben Sie Zeilen, Schlüssel, Einheiten und leere Zellen. Beispiel für die Wartungsliste: Eine Zeile je Anlage. Die Standortnummer behält führende Nullen. Ein leeres Prüfdatum bedeutet unbekannt.

### Externe Quellen

Prüfen Sie unter Einstellungen, Organisation, Funktionen den Status der Datenquellen. Ein freigeschalteter URL-Import übernimmt einzelne Webseiten. Er belegt keine laufende Synchronisierung.

Falls Ihre Umgebung den jeweiligen Anschluss anbietet, eignen sich Confluence für freigegebene Arbeitsanweisungen, GitLab für technische Dokumentation, Notion für Projektnotizen und RSS für Änderungsmeldungen. In unserer Testumgebung waren externe Datenquellen noch nicht verfügbar.

Beginnen Sie mit einem freigegebenen Testordner und Leserechten. Ändern Sie einen Satz in der Quelle. Prüfen Sie nach dem Abgleich, ob der neue Satz gefunden wird und die alte Fassung erkennbar ist. Testen Sie auch mit einem Konto ohne Zugriff. Bleibt der Abgleich aus, nutzen Sie einen datierten Export und benennen eine verantwortliche Person.

## Was ist in Ihrer Umgebung freigeschaltet?

Unter Einstellungen, Organisation, Funktionen sehen Sie den Status jeder Funktion. Er gilt für Ihre Organisation und kann von unserer Testumgebung abweichen.

* **An:** Die Organisation erlaubt die Funktion. Selbst angelegte Modelle sind zum Beispiel nur nutzbar, solange **Eigene Modelle** auf **An** steht.
* **Aus:** Die Funktion wird angeboten, ist aber ausgeschaltet. Prüfen Sie die Voraussetzungen; danach kann ein Administrator sie einschalten.
* **Noch nicht verfügbar:** Die Funktion wird in Ihrer Umgebung derzeit nicht angeboten, Sie können sie nicht einschalten.

In unserer Testumgebung (geprüft am 14. Dezember 2026) waren eigene Modelle und MCP-Dienste an. Websuche, externe Datenquellen, Code-Umgebung und Kanäle zeigten Noch nicht verfügbar. Das ist ein Beispiel und keine Zusage: Wir sagen diese Funktionen oder einen bestimmten Kanal oder Anschluss für Ihre Umgebung nicht zu. Maßgeblich ist, was unter Einstellungen, Organisation, Funktionen angezeigt wird. Die Anzeige eines Schalters allein belegt keine nutzbare Verbindung.

Ein Kanal legt fest, wo jemand eine Frage stellt. Eine Datenquelle liefert das Material für die Antwort. Über einen MCP-Dienst kann ein Agent ein externes Werkzeug aufrufen. Das bedeutet nicht automatisch, dass externe Programme auf Company Brain zugreifen können.

[Administration](administration.md)
