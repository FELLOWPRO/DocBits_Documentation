# Validierungsbildschirm

[Videothek](../../../video-library.md) · Anwender · 1:36 · [Kapitel und Untertitel](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/de.html) · [Transkript](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/de.txt)

Vergleichen Sie OCR-Text und Original. Suchen Sie danach die beanstandete Regel.

[Die erste Rechnung in 15 Minuten](../../../practice/first-invoice.md) · [Kopffeld-Check: Woher die Daten kommen](header-field-check.md) · [Regelausführungsprotokolle](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

## Rechnung als Prüfer korrigieren und speichern

Vergleichen Sie die Originalrechnung mit den Feldern und drei Positionen, korrigieren Sie die Rechnungsnummer und prüfen Sie den gespeicherten Wert nach dem Neuladen. Die Aufnahme verwendet eine synthetische elektronische Rechnung und ein normales Prüferkonto. Diese Korrektur zu speichern ist getrennt von Extraktionstraining, Freigabe und Export.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/de.mp4" %}

[Mit Untertiteln ansehen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/de.html)

## Eine Rechnung prüfen und abschließen

Prüfen Sie eine Rechnung vom Dashboard bis zur Übergabe: Vergleichen Sie Lieferant, Datum, Rechnungsnummer, Beträge und Währung mit dem Original und lesen Sie einen Pflichtfeldhinweis. Übernehmen Sie die Rechnungsnummer direkt aus dem Beleg, bestätigen Sie die Zuordnung und speichern Sie die Extraktionsregel mit **Regeln speichern**. Im Beispiel wird die geprüfte Rechnung anschließend zur Freigabe weitergegeben. Die verfügbaren Aktionen hängen von Ihren Berechtigungen und Ihrem Ablauf ab.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-review-customer/v2/de.mp4" %}

## Validierungsansicht öffnen und bedienen

Öffnen Sie ein Dokument im Dashboard. In der **Feldvalidierung** vergleichen Sie die bearbeitbaren Felder mit dem Originalbeleg daneben. Dokumenttyp und konfiguriertes Layout bestimmen, welche Felder, Tabellen und Aktionsschaltflächen erscheinen. Verschieben Sie die Trennlinie, um den Feldern oder dem Beleg mehr Platz zu geben.

Bei mehrseitigen Belegen nutzen Sie die Seitensteuerung; mit dem Zoom lesen Sie kleine Schrift. Die Pfeile am unteren Rand wechseln zwischen Dokumenten und sind von der Seitensteuerung getrennt.

### Dokumentursprung

Prüfen Sie den **Dokumentursprung**, bevor Sie Datumsangaben und Beträge kontrollieren. Er bestimmt, wie DocBits Datums- und Zahlenformate interpretiert; er übersetzt den Beleg nicht und ändert nicht die Sprache der Oberfläche. Wählen Sie den zum Beleg passenden Ursprung und vergleichen Sie die angezeigten Werte mit dem Original.

Eine Änderung des Ursprungs öffnet einen Bestätigungsdialog. Wenn Sie fortfahren, startet die Dokumentverarbeitung erneut. Prüfen Sie danach die neu gelesenen Werte.

## Ein Feld korrigieren und die Belegstelle anlernen

Wenn die Rechnungsnummer nicht richtig gelesen wurde:

1. Wählen Sie das Feld **Rechnungsnummer**.
2. Klicken Sie doppelt auf die vollständige Nummer im Originalbeleg oder markieren Sie den Bereich, der sie enthält.
3. Prüfen Sie die vorgeschlagene Feldzuordnung und bestätigen Sie sie gegebenenfalls mit dem Häkchen.
4. Kontrollieren Sie den Feldwert und die markierte Belegstelle. Wählen Sie den Bereich erneut, wenn die Nummer unvollständig ist oder zu einem anderen Feld gehört.
5. Speichern Sie das Dokument. Um die Extraktionsregel zu behalten, wählen Sie zusätzlich **Regeln speichern** und bestätigen Sie den Dialog.

<figure><img src="../../../.gitbook/assets/validation-source-selection-de-2026.png" alt="Die im Original ausgewählte Rechnungsnummer mit ihrer Zuordnung zum Feld. Bestätigen Sie die Zuordnung, bevor Sie die Regel speichern."><figcaption><p>Die im Original ausgewählte Rechnungsnummer mit ihrer Zuordnung zum Feld. Bestätigen Sie die Zuordnung, bevor Sie die Regel speichern.</p></figcaption></figure>

{% hint style="info" %}
Eine eingetippte Korrektur ändert den Wert dieses Dokuments; sie erzeugt nicht die für dieses Extraktionstraining nötige Zuordnung zur Belegstelle. Wählen Sie den Wert im Original, bestätigen Sie die Zuordnung und speichern Sie die Regel, damit DocBits sie bei Dokumenten wiederverwenden kann, die es demselben Layout zuordnet. Meist stammen sie vom selben Lieferanten. Bei direkt aus E-Rechnungsdaten gelesenen Dokumenten steht dieses bildbasierte Training nicht zur Verfügung.
{% endhint %}

### Die Schaltflächen im Popup für den Feldwert

Wenn Sie auf dem Beleg einen Bereich auswählen, öffnet sich über der Auswahl ein kleines Popup mit runden Schaltflächen. Bewegen Sie den Mauszeiger über eine Schaltfläche, um zu lesen, was sie bewirkt: den extrahierten Wert löschen, ihn leeren oder die Zuordnung bestätigen. Der Tooltip erscheint nach kurzer Verzögerung und verwendet dieselbe Formulierung wie der zugängliche Name der Schaltfläche.

## Speichern, Regeln speichern und weitergeben

| Aktion | Wirkung |
| --- | --- |
| **Speichern** — Diskettensymbol über den Feldern | Speichert Änderungen am aktuellen Dokument. Es wird dadurch allein weder freigegeben noch exportiert. |
| **Regeln speichern** | Speichert Extraktionsregeln anhand des Dokuments und seiner Belegzuordnungen. Das ist vom Speichern der Feldwerte zu unterscheiden. |
| **Exportieren**, Freigabe oder eine andere konfigurierte Aktion | Übergibt das Dokument nach den entsprechenden Prüfungen an den nächsten konfigurierten Verarbeitungsschritt. Aktion und Zielstatus hängen vom Ablauf und Ihren Berechtigungen ab. |

Im Video wird die geprüfte Rechnung zur Freigabe eingereicht. Eine Schaltfläche mit der Beschriftung **Exportieren** bedeutet nicht automatisch, dass die Rechnung bereits im Ziel-ERP angekommen ist. Prüfen Sie den neuen Status im Dashboard und mögliche Verarbeitungsfehler.

## Pflichtfelder und Prüfmeldungen

Ein roter Rahmen oder ein Warnsymbol weist auf ein Feld hin. Lesen Sie die Infomeldung: Fehlt ein Pflichtwert, muss die Extraktion geprüft werden oder ist eine konfigurierte Prüfung fehlgeschlagen? Ein sichtbarer Wert allein bestätigt noch nicht, dass das Feld gültig ist.

Vergleichen Sie Lieferant, Rechnungsnummer, Datumsangaben, Beträge und Währung mit dem Original. Prüfen Sie bei Summen die betroffenen Kopffelder und gegebenenfalls die Positionen. Beheben Sie vor dem Weitergeben die in der Meldung genannte Ursache.

Manche Meldungen stammen aus einer Regel mit der Schwere **Warnung**. Sie verschwinden nicht von selbst: Wählen Sie unter dem Feld **Zur Kenntnis genommen**, um den Wert zu bestätigen; die Meldung wird dann durch **Zur Kenntnis genommen. Die Änderung des Wertes erfordert eine erneute Anfrage.** ersetzt. Bearbeiten Sie den Wert danach, kommt die Warnung zurück und Sie müssen sie erneut bestätigen. Ein Feld mit einem harten Fehler muss stattdessen korrigiert werden — dafür gibt es keine Schaltfläche.

Halten nur Warnungen ein Speichern oder einen Export zurück, zeigt der Bildschirm den Warntext des Felds in einem gelben Hinweis mit der Schaltfläche **Zur Kenntnis genommen** an und scrollt zu diesem Feld. Dieselbe Schaltfläche bestätigt alle gewarnten Felder auf einmal, wie der Link unter einem Feld. Ein echter Fehler erzeugt weiterhin die rote Meldung **Ein oder mehrere Felder müssen validiert werden.**

Die Prüfungen hängen vom Dokumenttyp und der Einrichtung Ihrer Organisation ab; siehe [Automatische Prüfungen](automatic-checks-on-the-validation-screen.md).

## Den Assistenten nutzen

Die Schaltfläche **Assistent** über den Feldern zeigt offene Prüfhinweise. Öffnen Sie sie und wählen Sie **Zum Feld**, um das betroffene Feld zu prüfen. KI-Fragen und Vorschläge hängen von der Aktivierung für Ihre Organisation und Ihren Berechtigungen ab. Sind sie nicht verfügbar, lesen Sie den Hinweis im Bereich. Vorschläge ändern das Formular; prüfen Sie sie und speichern Sie das Dokument, um die Änderungen zu behalten.

## Stammdaten über eine Suche auswählen

Felder mit einer eingerichteten Stammdatensuche können Lieferanten, Bestellungen oder andere Stammdaten durchsuchen. Öffnen Sie die Suchfunktion am Feld, grenzen Sie die Treffer ein und wählen Sie den richtigen Datensatz. Dabei können mehrere verbundene Felder befüllt werden; kontrollieren Sie diese ebenfalls. Die Werte stammen aus den Stammdaten und müssen nicht dem gedruckten Wortlaut entsprechen. Siehe [Fuzzy-Daten](fuzzy-data.md).

### Schreibgeschützte Felder

Ein schreibgeschütztes Feld bietet die Suchfunktion nicht an. Schreibgeschützt kann von einem gesperrten Dokument, von Ihren Feldberechtigungen oder von der Feldkonfiguration selbst kommen. Ein solches Feld behält den Wert, den eine Regel oder das Layout hineinschreibt; prüfen Sie diesen Wert, statt ihn erneut zu suchen.

## Rechnungspositionen im Validierungsbildschirm: extrahierte Tabelle prüfen <a id="review-line-items"></a>

Die Tabelle im Validierungsbildschirm zeigt die Rechnungspositionen, die DocBits aus dem Dokument gelesen hat. Vergleichen Sie Zeilen, Beschreibungen, Mengen, Preise und Beträge mit dem Original.

<figure><img src="../../../.gitbook/assets/ai-table-overview-de.png" alt="Tabellenbereich mit den Reitern KI Extrahierte Tabelle und Extrahierte Tabelle und vier Positionen"><figcaption><p>Der Tabellenbereich: oben die Reiter, darunter die Spaltenüberschriften und eine Zeile je Position.</p></figcaption></figure>

### Reiter über der Tabelle

* **KI Extrahierte Tabelle:** die Tabelle, die die KI gelesen hat. Dieser Reiter öffnet sich zuerst, wenn das Dokument eine KI-Tabelle hat. Ist er ausgegraut und zeigt den Tooltip *Tabelle AI Deaktiviert: Es wird eine benutzerdefinierte Tabelle verwendet.*, hat dieses Dokument keine KI-Tabelle: Entweder haben gespeicherte Regeln die Tabelle erzeugt oder die KI hat keine geliefert.
* **Extrahierte Tabelle:** die klassische Tabelle aus trainierten Tabellenregeln.
* **Bestellnummer:** die Zeilen einer Bestellung, sofern das Layout die Bestelltabelle enthält.

Welche Reiter erscheinen, hängt von den aktivierten Verfahren und dem Layout ab. Ein leerer oder fehlender Reiter erklärt allein noch kein Extraktionsproblem; siehe [Welcher Extraktionspfad wurde verwendet?](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md).

### Die Tabelle mit der Werkzeugleiste korrigieren

Klicken Sie in eine Zelle, um ihren Wert zu ändern. In der KI-Tabelle entfernt das **x** am Zeilenanfang die Zeile. Die Tabellensymbole befinden sich in der Leiste am unteren Bildschirmrand; fahren Sie mit der Maus über ein Symbol, um seinen Namen zu lesen.

| Symbol (Tooltip) | Zweck | Verfügbar |
| --- | --- | --- |
| **Zur Ansicht der Tabellenextraktion wechseln** | Tabellentraining für dieses Dokument öffnen. | Immer |
| **Leere gemappte Spalten hinzufügen** | Konfigurierte Spalten hinzufügen, die die KI nicht gefüllt hat, um die Werte einzutippen. | KI-Tabelle |
| **Nicht zugeordnete Spalten anzeigen** / **Nicht zugeordnete Felder ausblenden** | Spalten ein- oder ausblenden, die keiner konfigurierten Spalte zugeordnet sind. | Jede Tabelle |
| **Tabelle für diesen Lieferanten blockieren** | Tabellenextraktion für das Layout dieses Dokuments ausschalten. Dabei wird auch seine Tabelle geleert. | Immer |
| **Tabelle löschen** | Tabelle im Editor leeren. | KI-Tabelle |
| **Neue Tabellenspalte hinzufügen** | Eigene Spalte hinzufügen. | KI-Tabelle, nur Administratoren |
| **Neue Tabellenzeile hinzufügen** | Leere Zeile hinzufügen. | KI-Tabelle |
| **Tabellenvalidierung ignorieren** | Tabellenprüfungen für dieses Dokument ignorieren. | Immer |
| **Tabellenspalte wiederherstellen** | Gelöschte Spalten zurückholen. | KI-Tabelle |

Ist die Tabellenextraktion für das Layout ausgeschaltet, zeigt die Leiste statt dieser Symbole *Tabellenextraktion ist deaktiviert* und das Symbol **Lieferant entsperren**.

Diese Änderungen betreffen das aktuelle Dokument; speichern Sie es, um sie zu behalten. Wiederverwendbares Tabellentraining, KI-Tags und das Training von Kopffeldern sind getrennte Vorgänge. Siehe [Spalten und Korrekturen](../ai-table/columns-and-corrections.md), [KI-Tabellen-Tags](../ai-table/ai-table-tags.md) und [Tabellentraining](../../../administration-and-setup/setup/document-training/training-line-fields-table-training/README.md). Wie die KI die Tabelle erneut liest, steht unter [AI Table erneut extrahieren](../ai-table/README.md#re-extract-the-ai-table).

### Symbole in der Tabelle

* **Rotes Ausrufezeichen in einer Zelle oder am Zeilenanfang:** Ein Wert oder die Zeile besteht eine Prüfung nicht. Fahren Sie mit der Maus darüber, um die Meldung zu lesen.
* **Grüner Haken oder Warndreieck in einer Zelle:** Die Stammdatensuche hat einen passenden Datensatz gefunden oder nicht gefunden.
* **Kleines Symbol neben einem Spaltennamen der KI-Tabelle:** zeigt, wie die KI die Spalte zugeordnet hat. Sie sehen es nur, wenn Sie Zugriff auf die Analysen haben.
* **Training angewendet** oder **Kein Training angewendet** unter der KI-Tabelle: zeigt, ob der letzte Lauf ein gespeichertes Training verwendet hat.

### Was die Freigabe blockiert

Die Tabelle hält das Dokument in diesen Fällen zurück:

* Eine Pflichtspalte ist in einer Zeile leer oder eine Zelle, die bestätigt werden muss, wurde nicht bestätigt.
* Ein Datum, eine Zahl oder ein Betrag lässt sich nicht als solcher Wert lesen.
* Die Positionssumme passt nicht zu Menge, Einzelpreis, Zuschlägen und Rabatt.
* Eine gefüllte Spalte ist nicht zugeordnet, während nicht zugeordnete Spalten eingeblendet sind. Ordnen Sie die Spalte zu oder blenden Sie die nicht zugeordneten Spalten aus.

Weicht die Summe der Positionssummen vom Nettobetrag im Kopf ab, kann eine Warnung das Dokument zurückhalten, bis Sie **Zur Kenntnis genommen** wählen.

**Tabellenvalidierung ignorieren** lässt dieses eine Dokument ohne die Tabellenprüfungen passieren. Für einen ganzen Dokumenttyp erreicht ein Administrator dasselbe mit **Tabellenvalidierung überspringen** in den Einstellungen des Dokumenttyps. Meldungen können weiterhin in den Zeilen erscheinen, und die Kopfprüfungen gelten weiter. Die Meldungen und ihre Behebung erklärt [Fehlerbehebung bei der Tabellenextraktion](../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md).

Lesen Sie vor einer neuen KI-Extraktion den Bestätigungsdialog: Bestehende Bestellzuordnungen werden gegebenenfalls entfernt und müssen neu erstellt werden.

## Belegansicht und Zusammenarbeit

Bewegen Sie den Mauszeiger über ein Symbol, um seine Bezeichnung zu lesen. Manche Werkzeuge stehen nur mit bestimmten Modulen, Dokumenttypen oder Berechtigungen zur Verfügung.

| Werkzeug | Verwendung |
| --- | --- |
| **Vergrößerungsglas** und Zoom | Kleine Details im Original lesen. |
| **Dokument in einem neuen Fenster öffnen** | Dasselbe Belegbild in einem eigenen Fenster anzeigen, etwa auf einem zweiten Monitor. Die Oberfläche kennzeichnet dies als Chrome-Funktion. |
| **Tastaturkurzbefehle** | Hilfe zu Kurzbefehlen öffnen; siehe [Tastenkombinationen](keyboard-shortcuts.md). |
| **Aufgaben** | Interne Arbeiten für eine Person oder Gruppe anlegen und verfolgen. |
| **Aktivitäts-Stream** | Aufgezeichnete Aktivitäten am Dokument ansehen. |
| **Genehmigungsverlauf** | Freigaben und Ablehnungen ansehen, wenn die Funktion aktiviert ist. |
| **Anmerkungsmodus** | Notizen auf dem Beleg ergänzen, wenn Anmerkungen aktiviert sind. |
| **Merge / add pages** | Dokumente oder fehlende Seiten über den angebotenen Dialog zusammenführen. Prüfen Sie vor dem Bestätigen die ausgewählten Seiten. |
| **OCR-Ansicht** | Bereits erkannten Text ansehen. Das Öffnen startet keine neue OCR-Extraktion. Bei bestimmten elektronischen Dokumenten ist die Funktion nicht verfügbar. |
| **Ticket erstellen** | Eine Supportanfrage mit Dokumentbezug und Fehlerbeschreibung vorbereiten. Interne Aufgaben werden getrennt bearbeitet. |
| **Skript-Logs** | Meldungen von Dokumentskripten ansehen, wenn das Skriptmodul aktiv ist. Die Ansicht zeigt Protokolle und ist kein Skripteditor. |

## Weitere Optionen und Administratoreinstellungen

Bei Rechnungen öffnet **Mehr Optionen → Dokumentenfluss** den Verarbeitungsablauf. Je nach Berechtigung und Einrichtung kann das Menü auch das Aufteilen von Dokumenten, einen Zugang zur Layoutvorlage und Extraktionseinstellungen für das Layout dieses Dokuments enthalten.

**E-Text verwenden, falls verfügbar**, **Strukturierte Extraktion nutzen (KI)** und **KI-Modell** sind Extraktionseinstellungen für das Layout, das DocBits für dieses Dokument erkannt hat, und keine gewöhnlichen Feldkorrekturen. Nur berechtigte Administratoren können sie ändern. Beachten Sie den Neustartdialog, wenn eine Änderung eine erneute Verarbeitung verlangt. Eine Layoutvorlage konfiguriert die Validierungsmaske; sie verändert nicht das gedruckte Rechnungslayout. Siehe [Lieferantenspezifisches KI-Modell](supplier-specific-ai-model-for-field-and-table-extraction.md).

## Wenn Bearbeiten oder Weitergeben nicht möglich ist

Lesen Sie den angezeigten Grund: Das Dokument kann gesperrt, schreibgeschützt, in einem anderen Verarbeitungsstatus oder für Ihre Rolle eingeschränkt sein. Beheben Sie Prüfmeldungen und klären Sie Berechtigungen oder Einstellungen mit der zuständigen Person oder Administration. Bei einem verbleibenden Fehler helfen die [Fehlerbehebung](troubleshooting/README.md) oder ein Supportticket mit Dokument und genauer Meldung.

Zur Seitenorganisation siehe [PDF aufteilen und Seiten organisieren](../dashboard/manual-pdf-splitting.md).
