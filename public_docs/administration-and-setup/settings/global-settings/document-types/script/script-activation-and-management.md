# Skriptaktivierung und -verwaltung

## Videoanleitung: Skripte verwalten

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/doc-config-manage-scripts/v4/de.mp4" %}
Die Skripte eines Dokumenttyps verwalten
{% endembed %}

Das Video zeigt die Skriptliste mit Filtern und Sortierung, das Ein- und Ausschalten von Skripten, das Kopieren, den Versionsverlauf und das Löschen mit Bestätigung.

Administratoren verwalten mit **Skripte** die Verarbeitungsregeln eines Dokumenttyps. Diese Anleitung zeigt, wo Sie Skripte finden, wie Sie sie ein- oder ausschalten und wie Sie ein veröffentlichtes Skript sicher ändern.

## Ein Skript finden

**Voraussetzungen:** Das Modul **Document Script** muss für Ihre Organisation aktiviert sein (sonst wird der Link **Skripte** nicht angezeigt), und der Editor erfordert ein Administratorkonto. Ohne Zugriff zeigt der Editor eine Karte **Kein Zugriff**.

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Wählen Sie beim Dokumenttyp, den Sie verwalten möchten, **Skripte**. Die Seite listet die Skripte für diesen Dokumenttyp auf. Die Liste öffnen Sie auch über das Skript-Symbol im Validierungsbildschirm.
3. Suchen Sie nach Name, Dokumenttyp, Untertyp des Dokuments oder Auslöser, oder grenzen Sie die Liste mit **Alle**, **Aktiv** und **Inaktiv** (mit Zählern) ein.
4. Öffnen Sie das **Filter**-Popover, um nach **Dokumenttyp**, **Auslöseereignis** und einem Zeitraum **Geändert von / bis** zu filtern. **Anwenden** wendet den Filter an, **Zurücksetzen** setzt ihn zurück.
5. Wählen Sie die Sortierung mit den Sortierschaltflächen: **Execution order** (Standard), **A-Z**, **Z-A**, zuletzt geändert zuerst oder zuletzt.

<figure><img src="../../../../../.gitbook/assets/scripts-filter-popover-20261207-de.png" alt="Das geöffnete Filter-Popover der Skriptliste mit Auslösendes Ereignis, Geändert von und Geändert zu, Filter Löschen und Anwenden"><figcaption><p>Das Filter-Popover: Auslösendes Ereignis und ein Änderungszeitraum. Anwenden filtert die Liste, Filter Löschen setzt sie zurück.</p></figcaption></figure>

Jede Karte zeigt den Skriptnamen, die Ausführungsreihenfolge als nummerierten Chip, den Auslöser, die Version, wer das Skript erstellt und zuletzt geändert hat, und den Status. Ein Abzeichen **Standard** kennzeichnet ein von DocBits bereitgestelltes Standardskript: Es ist schreibgeschützt und kann nicht gelöscht werden. Der Stift öffnet den Editor; das Kopieren-Symbol dupliziert das Skript (der Dialog schlägt den Namen „<Name> (Copy)“ vor); das Papierkorb-Symbol löscht das Skript nach einer Bestätigung. **Neu** öffnet den Editor für ein neues Skript. Gibt es noch kein Skript, zeigt die Seite **Noch keine Skripte** mit einer Schaltfläche zum Erstellen.

### Mehrere Skripte gleichzeitig bearbeiten

Wählen Sie mehrere Karten aus, um die Auswahlleiste anzuzeigen. Sie bietet **Aktivieren**, **Deaktivieren**, **Kopieren** und **Löschen** für alle ausgewählten Skripte; das Löschen verlangt eine Bestätigung („Mehrere Skripte löschen?“) und überspringt **Standard**-Skripte. In der Leiste ist eine Schaltfläche **Exportieren** sichtbar, der Export ist aber noch nicht verfügbar.

<figure><img src="../../../../../.gitbook/assets/core2170-script-execution-order-list-de.png" alt="Skriptliste eines Dokumenttyps, nach Ausführungsreihenfolge sortiert; jede Karte zeigt neben dem Skriptnamen einen nummerierten Chip mit der Ausführungsreihenfolge"><figcaption><p>Der nummerierte Chip auf jeder Karte ist die Ausführungsreihenfolge des Skripts.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc-653-script-scripts-list-inactive-de-20261011.png" alt="Skriptliste für den Dokumenttyp Rechnung mit einem inaktiven Dokumentationsbeispiel und den Filtern Alle, Aktiv und Inaktiv"><figcaption><p>Prüfen Sie den Status rechts auf der Skriptkarte, bevor Sie ihn ändern.</p></figcaption></figure>

## Ausführungsreihenfolge festlegen

Mit **Execution order** steuern Sie die Reihenfolge von Skripten, die den **selben Auslöser** haben: Kleinere Zahlen laufen zuerst. Skripte mit unterschiedlichen Auslösern laufen in der Reihenfolge der Verarbeitungsschritte (zum Beispiel **After Extraction** vor **Before Validation**), unabhängig von ihren Nummern. Skripte mit dem Auslöser **All** laufen nach den Skripten der konkreten Auslöser.

1. Öffnen Sie das Skript im Editor.
2. Geben Sie im Feld **Execution order** eine ganze Zahl ab 0 ein. Lassen Sie das Feld leer, um 0 zu behalten.
3. Speichern Sie das Skript. Buchstaben, Dezimalzahlen und negative Zahlen werden mit einer Fehlermeldung am Feld abgelehnt, und es wird nichts gespeichert.

Wenn Sie die Ausführungsreihenfolge ändern und danach eine Version aktivieren, speichert DocBits zuerst das Skript und aktiviert die Version erst, wenn dieses Speichern erfolgreich war.

<figure><img src="../../../../../.gitbook/assets/core2170-script-execution-order-editor-de.png" alt="Skript-Editor mit dem Feld Execution order rechts neben der Auslöser-Auswahl"><figcaption><p>Die Ausführungsreihenfolge im Skript-Editor.</p></figcaption></figure>

## Ein Skript aktivieren oder deaktivieren

Verwenden Sie den Schalter **Aktiv/Inaktiv** auf der Skriptkarte. Die Änderung wird sofort gespeichert; die Zähler der Liste aktualisieren sich entsprechend. Ein inaktives Skript bleibt zum Ansehen oder Bearbeiten verfügbar, läuft aber während der Dokumentenverarbeitung nicht.

**Prüfen Sie den Status nach dem Erstellen eines Skripts.** Sehen Sie sich nach dem Speichern eines neuen Skripts den Schalter **Aktiv/Inaktiv** auf seiner Karte an und stellen Sie ihn auf **Inaktiv**, wenn das Skript nur ein Entwurf oder ein Testbeispiel ist.

## Ein bestehendes Skript ändern

1. Wählen Sie die Skriptkarte oder ihr Stift-Symbol aus. Eine veröffentlichte Version ist schreibgeschützt, Sie können sie nicht direkt überschreiben.
2. Wählen Sie im **Versionsverlauf** das Stift-Symbol der Version aus, die Sie ändern möchten. Dadurch wird ein **Entwurf** auf Grundlage dieser Version erstellt.
3. Bearbeiten Sie den Entwurf und wählen Sie das Speichern-Symbol. Prüfen Sie vor dem Speichern Name, Dokumenttyp, Auslöser und Code.
4. Testen Sie das geänderte Skript mit repräsentativen Dokumenten in einer Testumgebung (der Editor hat keine Schaltfläche **Test**). Wenn es bereit ist, wählen Sie das Häkchen-Symbol für den Entwurf im **Versionsverlauf**, um diese Version aktiv zu machen. DocBits warnt, dass nicht gespeicherte Änderungen verloren gehen, wenn Sie eine andere Version aktivieren.
5. Kehren Sie zur Skriptliste zurück und prüfen Sie den Schalter **Aktiv/Inaktiv** der Karte. Die im Versionsverlauf mit **AKTIV** markierte Version bezeichnet die ausgewählte Version; der Kartenschalter steuert, ob das Skript ausgeführt wird.

<figure><img src="../../../../../.gitbook/assets/dbdc-653-script-script-published-version-de-20261011.png" alt="Veröffentlichte Skriptversion als schreibgeschützt dargestellt mit Hinweis, sie als Entwurf zu kopieren"><figcaption><p>Eine veröffentlichte Version kann nicht direkt bearbeitet werden. Verwenden Sie den Stift im Versionsverlauf, um einen Entwurf zu erstellen.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc-653-script-script-editable-draft-de-20261011.png" alt="Bearbeitbarer Entwurf im Versionsverlauf neben der aktuell aktiven Skriptversion"><figcaption><p>Speichern und prüfen Sie den Entwurf, bevor Sie ihn zur aktiven Version machen.</p></figcaption></figure>

### Versionsverlauf

**Show Version History** öffnet eine Liste aller Versionen des Skripts. Jede Version zeigt ihren Status (**ENTWURF**, **AKTIV** oder **GENEHMIGT**), den Benutzer und die folgenden Aktionen; mit **Mehr laden** sehen Sie ältere Versionen.

* **Als aktiv markieren** (Häkchen-Symbol): macht die Version zur aktiven.
* **Version wiederherstellen**: stellt eine ältere Version wieder her. Für die aktive oder genehmigte Version wird sie nicht angeboten.
* **Entwurf erstellen** (Stift-Symbol): erstellt aus der Version einen bearbeitbaren Entwurf.
* **Entwurf löschen**: entfernt einen Entwurf. Er wird nur für Entwürfe angeboten, und nur solange das Skript mehr als eine Version hat.

Wenn Sie eine andere Version aktiv machen, warnt DocBits, dass nicht gespeicherte Änderungen verloren gehen. **Undo Unsaved Changes** in der Symbolleiste verwirft Ihre nicht gespeicherten Änderungen.

<figure><img src="../../../../../.gitbook/assets/script-editor-version-history-20261207-de.png" alt="Der Skript-Editor mit Name, Dokumenttyp, Auslöser und Execution order, dem Code und dem geöffneten Versionsverlauf mit der aktiven Version 2 und der genehmigten Version 1"><figcaption><p>Der Editor eines veröffentlichten Skripts mit dem Versionsverlauf: aktive Version 2 und genehmigte Version 1.</p></figcaption></figure>

Beispielskripte und verfügbare Funktionen finden Sie unter [Skripterstellung in DocBits](scripting-in-docbits/README.md).
