# Spalten bearbeiten und löschen

Die Checkboxen steuern Pflichtwerte, Bearbeitbarkeit und Sichtbarkeit. KI Nutzen wird gesondert über die unten erklärte dreistufige Auswahl konfiguriert.

Flags und KI Nutzen werden direkt in der Liste geändert. Der Titel wird direkt in der Zeile oder im Dialog *Übersetzungsschlüssel aktualisieren* bearbeitet (siehe unten).

**Wo:** Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Karte des Dokumenttyps → Link **Tabellen** (nur Administratoren)

## Ein Flag umschalten

Aktivieren oder deaktivieren Sie das Kontrollkästchen in der Zeile. Die Änderung wird sofort gespeichert; es erscheint keine Bestätigungsmeldung.

| Flag | An | Aus |
|---|---|---|
| **Ist Erforderlich** | Die Freigabe ist blockiert, solange die Spalte in einer beliebigen Zeile leer ist; die Validierungsmaske markiert die Zelle. | Leere Zellen sind erlaubt. |
| **Schreibgeschützt** | Der Wert wird angezeigt, kann aber nicht überschrieben werden. Verwenden Sie dies für Werte, die aus einem Lookup oder einem Skript stammen. | Benutzer können die Zelle bearbeiten. |
| **Versteckt** | Die Spalte verschwindet aus der Validierungsmaske und aus dem Export. Ihre Daten bleiben erhalten. | Die Spalte wird angezeigt und exportiert. |


{% hint style="info" %}
Flags gelten für Dokumente, die **nach** der Änderung hochgeladen oder neu gestartet werden. Offene Dokumente behalten ihre aktuelle Tabelle, bis sie neu gestartet werden.
{% endhint %}

## Den Titel umbenennen

Es gibt zwei Wege:

* Klicken Sie in der Liste auf den Titel, ändern Sie den Text im Popup *Titel aktualisieren* und drücken Sie die Eingabetaste.
* Klicken Sie in der Spalte *Aktionen* auf das Übersetzungs-Symbol, um den Dialog *Übersetzungsschlüssel aktualisieren* zu öffnen. Er zeigt den *Spaltenname* (schreibgeschützt), den *Titel* und den *Übersetzungsschlüssel* (schreibgeschützt, mit der Schaltfläche **Auto-Generate**) sowie die Schaltflächen **Zurück** und **Update**. Nach **Update** erscheint eine Bestätigungsmeldung.

<figure><img src="../../../../../.gitbook/assets/table-columns-translation-key-20261207-de.png" alt="Dialog Übersetzungsschlüssel aktualisieren für die Spalte ITEM_NUMBER mit Spaltenname, Titel und Übersetzungsschlüssel und den Buttons Zurück und Update"><figcaption><p>Der Dialog <strong>Übersetzungsschlüssel aktualisieren</strong>.</p></figcaption></figure>

Das Info-Symbol daneben zeigt, welche Bezeichnung aktuell gilt und woher sie stammt. Nur die Bezeichnung ändert sich; der technische *Spaltenname* bleibt gleich, sodass Skripte, Export-Mappings und trainierte Regeln weiter funktionieren.

## Typ oder Tabelle ändern

Nicht möglich. Blenden Sie die Spalte aus (oder löschen Sie sie, wenn es Ihre eigene ist) und fügen Sie eine neue mit dem richtigen Typ hinzu.

## Eine Spalte löschen

Die Löschen-Aktion wird nur für Spalten angeboten, die Ihre Organisation angelegt hat. Standardspalten können nicht gelöscht werden; blenden Sie sie aus.

1. Öffnen Sie das Drei-Punkte-Menü in der Spalte *Aktionen* und wählen Sie **Löschen**. Bei Standardspalten fehlt dieser Eintrag.

<figure><img src="../../../../../.gitbook/assets/table-columns-row-menu-20261207-de.png" alt="Liste Tabellenspalten mit geöffnetem Drei-Punkte-Menü einer Zeile, das den Eintrag Löschen zeigt"><figcaption><p>Das Drei-Punkte-Menü einer Spalte bietet <strong>Löschen</strong>.</p></figcaption></figure>
2. Die Spalte wird sofort gelöscht. Es gibt keinen Bestätigungsdialog, prüfen Sie die Zeile also, bevor Sie klicken.

Was passiert:

* Die Spalte wird aus der Konfiguration entfernt. Dokumente, die **ab jetzt** verarbeitet werden, haben sie nicht mehr.
* Bereits extrahierte Dokumente behalten die Spalte und ihre Werte, bis sie neu gestartet werden.
* Trainierte Regeln, die diese Spalte zugeordnet hatten, funktionieren für die anderen Spalten weiter; die Zuordnung zur gelöschten Spalte wird ignoriert.
* Wird die Spalte in einem Export-Mapping oder einem Skript referenziert, entfernen Sie diesen Verweis; andernfalls schlägt der Export oder das Skript mit einem Fehler wegen einer fehlenden Spalte fehl.

## Ein Löschen rückgängig machen

Eine gelöschte Spalte kann nicht aus der Liste wiederhergestellt werden. Sie können sie mit demselben Titel erneut hinzufügen: Der technische Name wird aus dem Titel abgeleitet, daher erhält die neue Spalte denselben *Spaltenname*. Prüfen Sie anschließend, ob Mappings und Skripte wie erwartet funktionieren.

## Use AI: Standard, Ja oder Nein

Öffnen Sie die [Tabellenspalten](README.md) des richtigen Dokumenttyps und der richtigen Tabelle. **KI Nutzen** ist eine dreistufige Auswahl, keine Checkbox. Die Auswahl wird unmittelbar gespeichert.

| Auswahl im aktuellen Menü | Bedeutung für das Basisschema |
| --- | --- |
| **Standard · angefordert** oder **Standard · nicht angefordert** | Übernimmt die DocBits-Vorgabe für diesen Dokumenttyp und Spaltennamen. Standard bedeutet weder immer an noch immer aus. |
| **Ja · angefordert** | Fordert diese konfigurierte Spalte ausdrücklich von der KI an. |
| **Nein · nicht angefordert** | Fordert sie im Basisschema nicht an, auch wenn sie zur KI-Standardauswahl gehört. |

Zurück auf **Standard** entfernt die ausdrückliche Ja-/Nein-Auswahl. Eine neu angelegte eigene Spalte gehört normalerweise nicht zur KI-Standardauswahl; setzen Sie sie auf **Ja**, wenn die KI sie liefern soll. Die Liste der KI-Standardspalten ist nicht identisch mit allen mitgelieferten Spalten. Die angezeigte Wirkung und die Vorschau sind maßgeblich.

**Ist Erforderlich**, **Schreibgeschützt** und **Versteckt** haben andere Aufgaben: Vollständigkeitsprüfung, Bearbeitbarkeit und Sichtbarkeit. Keines dieser Merkmale ersetzt die KI-Auswahl. **Nein** löscht weder die Spalte noch vorhandene Werte und verhindert nicht, dass Regeln, Skripte oder andere Quellen Werte liefern. Lieferantentraining und zusätzliche KI-Tags können den Laufauftrag erweitern; lösen Sie Widersprüche dort ebenfalls auf. Ein rein regelbasiertes Ergebnis wird durch den Structured-Output-Schalter nicht automatisch ersetzt.

Siehe auch [Structured Output für Tabellen](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
