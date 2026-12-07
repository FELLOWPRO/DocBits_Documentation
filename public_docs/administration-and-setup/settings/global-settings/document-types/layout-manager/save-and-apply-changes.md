# Änderungen speichern und anwenden

Änderungen im Layout Builder sind erst wirksam, wenn Sie sie speichern. Beim Speichern wird das Layout für den Dokumenttyp abgelegt, sodass neue Dokumente es verwenden.

## Änderungen speichern

Wählen Sie nach der Bearbeitung des Layouts in der Kopfzeile oben rechts **Speichern** oder drücken Sie **Strg+S** (**Cmd+S** auf dem Mac).

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-saved-20261207-de.png" alt="Layout Builder mit Layoutname, Dokumenttyp und Layouttyp links sowie den Symbolen Vorlage automatisch erzeugen, Rückgängig, Wiederholen, JSON bearbeiten, JSON kopieren, Layout-Einstellungen und dem ausgegrauten Button Speichern rechts"><figcaption>Der Button Speichern befindet sich oben rechts im Layout Builder.</figcaption></figure>

Während Sie arbeiten, zeigt die Kopfzeile den Stand Ihrer Änderungen:

- **Speichern** ist ausgegraut, solange das Layout unverändert ist – es gibt nichts zu speichern.
- **Nicht gespeicherte Änderungen** erscheint, sobald Sie das Layout ändern, auch durch Umbenennen. **Speichern** ist dann verfügbar.

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-unsaved-20261207-de.png" alt="Kopfzeile des Layout Builders mit dem Hinweis Nicht gespeicherte Änderungen neben den Symbolen und dem aktiven Button Speichern"><figcaption>Der Hinweis auf nicht gespeicherte Änderungen erscheint, solange das Layout nicht gespeichert ist.</figcaption></figure>

Nach erfolgreichem Speichern wird der Hinweis durch den Zeitpunkt ersetzt, zu dem das Layout zuletzt gespeichert wurde.

Ein **Systemstandard**-Layout lässt sich nicht ändern. Seine Kopfzeile zeigt „This is a system default layout and cannot be edited.“ und hat keinen Button **Speichern**. [Klonen](README.md) Sie das Layout auf dem Tab **Layouts** und bearbeiten Sie die Kopie.

### Die Prüfung vor dem Speichern

Bevor ein Layout gespeichert wird, prüft DocBits es. Stimmt etwas nicht, listet ein Dialog jedes Problem auf, und die Auswahl eines Eintrags springt zum Element auf der Arbeitsfläche:

- das Layout hat **keinen Namen** (jedes Layout braucht einen – benennen Sie es mit dem Stift neben dem Namen um),
- ein **Feld wird doppelt verwendet**,
- eine **Gruppe ist leer**,
- ein Feld im Layout **existiert nicht mehr** in den [Feldeinstellungen](../fields/configuring-field-properties-1.md) des Dokumenttyps, zum Beispiel weil es umbenannt wurde.

Für den letzten Fall bietet der Dialog **Remove missing fields** und **Remove missing fields (and save)** an. Beide entfernen die betroffenen Elemente aus dem Layout; Sie können das Feld anschließend unter seinem neuen Namen erneut platzieren. Beheben Sie die anderen Probleme auf der Arbeitsfläche und wählen Sie erneut **Speichern**. Layouts, in denen ein Feldname doppelt vorkommt, werden zudem mit einer Meldung abgelehnt, die das Feld nennt.

### Mit nicht gespeicherten Änderungen verlassen

Wenn Sie den Layout Builder mit nicht gespeicherten Änderungen verlassen wollen, fragt DocBits **Discard changes?**. Wählen Sie **Cancel**, um zu bleiben und zu speichern, oder **OK**, um ohne Speichern zu verlassen. Dieselbe Frage erscheint, wenn Sie den Dokumenttyp, den Layouttyp oder im herkunftsbasierten Builder die Origin wechseln. Schließen Sie den Browser-Tab, warnt der Browser selbst.

<figure><img src="../../../../../.gitbook/assets/layout-builder-save-leave-prompt-de.png" alt="Dialog, der bestätigt, den Layout Builder mit nicht gespeicherten Änderungen zu verlassen"><figcaption>Bestätigung beim Verlassen mit nicht gespeicherten Änderungen.</figcaption></figure>

## Weitere Aktionen der Kopfzeile

Die weiteren Layout-Aktionen sind separate Symbolschaltflächen neben **Speichern**; fahren Sie mit der Maus über ein Symbol, um seinen Namen zu sehen:

- **Undo** und **Redo** – gehen in Ihren Änderungen im Builder zurück und vor. **Strg+Z** macht rückgängig, **Strg+Umschalt+Z** (oder **Strg+Y**) wiederholt; auf dem Mac verwenden Sie **Cmd** statt **Strg**. In einem Textfeld gilt das Rückgängig des Browsers.
- **Edit JSON** (bei einem schreibgeschützten Layout: **View JSON**) – zeigt oder bearbeitet die Rohdefinition des Layouts als JSON. Verwenden Sie es nur, wenn Sie das Layoutformat verstehen.
- **Copy JSON** – kopiert die Layoutdefinition in die Zwischenablage.
- **Layout settings** – öffnet die allgemeinen Einstellungen des Layouts, siehe unten.
- **Auto generate template** – erstellt ein Layout automatisch aus den Feldern des Dokumenttyps. Nur bei Feldvalidierungs-Layouts verfügbar.
- **Apply Default layout to Origins** und **Use default template** – werden nur angezeigt, wenn **Manage Layouts** für den Dokumenttyp ausgeschaltet ist (der herkunftsbasierte Builder, siehe [Origin-Layouts](../../../../setup/document-types/origin-layouts.md)). **Apply Default layout to Origins** kopiert das Standardlayout in die Layouts der von Ihnen gewählten Origins; **Use default template** setzt das aktuelle Layout nach Ihrer Bestätigung auf den Standard zurück. Beide ersetzen die angezeigte Anordnung; prüfen Sie daher zuerst Dokumenttyp und Layout oder klonen Sie das Layout vorher.

{% hint style="warning" %}
**Auto generate template** und **Use default template** ersetzen die Anordnung im Builder. Prüfen Sie das Ergebnis, bevor Sie **Speichern** wählen.
{% endhint %}

<figure><img src="../../../../../.gitbook/assets/layout-builder-settings-dialog-20261207-de.png" alt="Dialog Layout-Einstellungen mit den vier Kontrollkästchen Registerkarte Index anzeigen, Tab-Index automatisch generieren, Extraktion deaktivieren und Zeitzähler für die Validierung"><figcaption>Der Dialog <strong>Layout-Einstellungen</strong>.</figcaption></figure>

### Layout-Einstellungen

Das Symbol für die Layout-Einstellungen öffnet den Dialog **Layout-Einstellungen** mit Kontrollkästchen für das ganze Layout:

- **Registerkarte Index anzeigen** – zeigt die Tab-Index-Nummer an den Feldern im Builder, damit Sie die Tabulatorreihenfolge prüfen können. Es ist eine Anzeigehilfe für die Bearbeitung.
- **Tab-Index automatisch generieren** – Tab-Indizes werden den Eingabefeldern automatisch in fortlaufender Reihenfolge zugewiesen.
- **Extraktion deaktivieren** – blendet das graue Extraktions-Bestätigungsfeld in der Validierungsmaske aus.
- **Zeitzähler für die Validierung** – zeigt in der Validierungsansicht einen Zähler für die aufgewendete Zeit.

Denken Sie daran, nach der Änderung einer Einstellung **Speichern** zu wählen.

## Die Änderungen anwenden

Ein Layout wird nicht auf ein Dokument kopiert. DocBits wählt das Layout für ein Dokument bei jedem Öffnen des Dokuments und erneut nach dem Speichern, indem es die [Auswahlregeln](layout-selection-rules.md) gegen die aktuellen Werte des Dokuments prüft:

- Nach dem Speichern wird das aktualisierte Layout von jedem Dokument verwendet, dem die Regeln es zuweisen, neuen wie bereits verarbeiteten.
- Um zu ändern, welches Layout ein Dokument erhält, ändern Sie die Auswahlregeln, nicht das Layout.

## Die Änderungen testen

Öffnen Sie nach dem Speichern ein Dokument dieses Dokumenttyps und prüfen Sie, ob die Felder und Gruppen wie vorgesehen erscheinen. Fehlt etwas, kehren Sie zum Layout Builder zurück, passen das Layout an und speichern erneut.
