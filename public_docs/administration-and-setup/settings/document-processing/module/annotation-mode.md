# Anmerkungsmodus

Mit dem Anmerkungsmodus platzieren Sie Notizen direkt auf einem Dokument während der Validierung. Sie können eine Notiz bearbeiten, verschieben oder löschen, bevor Sie ein annotiertes PDF herunterladen. Ihr Administrator muss die Funktion zuvor für die Organisation einschalten. Enthält ein Dokument Annotationen, werden sie beim **Export nach IDM** einbezogen.

## Anmerkungsmodus einschalten

Ein Administrator öffnet **Einstellungen → Modul → Document Integration → Document Type** (Seitenleistengruppe **Dokumentenverarbeitung**) und schaltet **Annotation Mode** ein. Wenn Sie die Annotationsschaltfläche während der Validierung nicht sehen, bitten Sie einen Administrator, diese Einstellung und Ihren Zugriff zu prüfen.

<figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224104758.jpg" alt="Die Karte Document Type unter Einstellungen → Modul → Document Integration mit dem Schalter Annotation Mode"><figcaption><p>Die Karte Document Type unter Einstellungen → Modul → Document Integration. Der Schalter Annotation Mode ist hier eingeschaltet.</p></figcaption></figure>

{% embed url="https://youtu.be/ay0gGtwlqRE" %}
DocBits Document Processing: Dokumente markieren & Kommentare hinzufügen (Annotation Mode)
{% endembed %}

## Eine Notiz während der Validierung hinzufügen

1. Öffnen Sie das Dokument im [Validierungsbildschirm](../../../../end-user-and-partner-section/end-user-section/validation-screen/README.md).
2. Wählen Sie die **Sprechblase** in der Symbolleiste auf der rechten Seite. Ihr Tooltip lautet **Activate annotation-mode**. Wählen Sie sie erneut, um den Anmerkungsmodus zu verlassen.
3. Ziehen Sie über die Stelle im PDF, an der die Notiz erscheinen soll. Neben dem gewählten Bereich erscheint eine kleine Symbolleiste.
4. Wählen Sie den **Stift**, um **Create/Edit Annotation** zu öffnen. Geben Sie die Notiz in **Annotation-Text** ein. Sie können Schriftart und Größe wählen, **Bold** oder *Italic* verwenden und **Text-Color** festlegen. **Cancel** schließt den Dialog, ohne den Text zu übernehmen; **Save** übernimmt ihn in die gewählte Annotation.
5. Mit der **Diskette** in der Annotationssymbolleiste speichern Sie Ihre Änderung. Mit dem **Papierkorb** entfernen Sie die Annotation, wenn Sie sie nicht mehr brauchen.

<figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224105047.jpg" alt="Sprechblasen-Schaltfläche in der Validierungs-Symbolleiste zum Aktivieren des Anmerkungsmodus"><figcaption><p>Öffnen Sie den Anmerkungsmodus über die Validierungs-Symbolleiste.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224105556.jpg" alt="Annotationssymbolleiste mit Stift zum Bearbeiten, Diskette zum Speichern und Papierkorb zum Löschen"><figcaption><p>Die Symbolleiste erscheint, nachdem Sie einen Bereich im PDF gewählt haben.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224105351.jpg" alt="Dialog zum Erstellen und Bearbeiten einer Annotation mit Schriftart, Größe, Fett, Kursiv, Textfarbe und Textfeld"><figcaption><p>Schreiben und formatieren Sie die Notiz im Annotationsdialog.</p></figcaption></figure>

## Eine vorhandene Notiz verwalten

Wählen Sie im Anmerkungsmodus eine Notiz, um ihre Symbolleiste anzuzeigen. Mit dem **Stift** ändern Sie Text oder Formatierung, durch Ziehen verschieben Sie die gewählte Notiz, und mit dem **Papierkorb** löschen Sie sie. Sie können mehrere Annotationen im selben Dokument erstellen. Annotationen sind nur sichtbar, solange der Anmerkungsmodus eingeschaltet ist, und sie erscheinen im PDF, nachdem sie gespeichert wurden. Die Sprechblasen-Schaltfläche zeigt nicht an, ob ein Dokument bereits Notizen hat; schalten Sie den Anmerkungsmodus ein, um sie zu sehen.

<figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224105935.jpg" alt="Gespeicherte Beispielnotiz auf einer Rechnung mit den Schaltflächen zum Bearbeiten, Speichern und Löschen darunter"><figcaption><p>Eine gespeicherte Notiz bleibt im Anmerkungsmodus auf dem Dokument sichtbar.</p></figcaption></figure>

Annotationen stehen auch bei der [Dokumentgenehmigung](../../global-settings/document-types/more-settings/approval/README.md) zur Verfügung, wo Sie sie anzeigen, hinzufügen und ändern können. Zur Ausgabe über Infor IDM siehe [Export nach IDM](../../../../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md).

## Das Original-PDF oder das annotierte PDF herunterladen

Öffnen Sie im **Dashboard** das Drei-Punkte-Aktionsmenü des Dokuments. Wählen Sie **Download** für das Original-PDF oder **Download annotated PDF** für die Version mit den gespeicherten Notizen. Die Option für das annotierte PDF erscheint, nachdem eine Annotation gespeichert wurde. Das Menü bietet außerdem **Validate** (Validierungsbildschirm öffnen), **Assign to** (eine Person wählen), **Document flow** (den [Dokumentenfluss](../../../../end-user-and-partner-section/end-user-section/dashboard/document-flow.md) ansehen), **Restart** (das Dokument erneut verarbeiten), **Document Logs** (Aktivitäten ansehen) und **Delete** (das Dokument entfernen). Verwenden Sie diese Aktionen nur, wenn Sie das Dokument ändern oder prüfen möchten. Alle Einträge, ihre Bedingungen und Wirkungen werden unter [Zeilenaktionen](../../../../end-user-and-partner-section/end-user-section/dashboard/row-actions.md) erklärt.

<figure><img src="../../../../.gitbook/assets/iScreen Shoter - Google Chrome - 250224115302.jpg" alt="Aktionsmenü im Dashboard mit Download für das Original-PDF und Download annotated PDF für die gespeicherten Notizen"><figcaption><p>Wählen Sie im Aktionsmenü des Dokuments die benötigte PDF-Version.</p></figcaption></figure>
