# Benachrichtigungen verwalten

Öffnen Sie **Einstellungen → Kommunikation & Benachrichtigungen → E-Mail-Benachrichtigung**, um die Regeln Ihrer Organisation zu sehen. Eine Regel verknüpft einen Dokumentstatus mit einer E-Mail-Vorlage und einem Empfänger. Das folgende Beispiel zeigt eine Regel für Rechnungen.

## Beispiel: Eine Rechnung ist bereit zur Validierung

Bevor Sie eine Regel erstellen, bereiten Sie eine E-Mail-Vorlage für **Invoice** unter **Einstellungen → Kommunikation & Benachrichtigungen → E-Mail-Vorlagen** vor. Die Vorlage liefert den E-Mail-Betreff und die Nachricht.

1. Wählen Sie auf der Seite **E-Mail-Benachrichtigung** **+ Neu** aus.
2. Geben Sie einen Namen wie **Invoice ready for validation** ein, wählen Sie **Invoice** als Dokumenttyp und wählen Sie die vorbereitete E-Mail-Vorlage aus.
3. Wählen Sie **Ready for validation** als Status und **Medium** als Priorität. Setzen Sie **Zeiteinheit** auf **MINUTEN** und **Verzögerung** auf **10**. Die Mindestverzögerung für Minuten beträgt fünf.
4. Wählen Sie **E-Mail an zugewiesenen Benutzer/Gruppe senden**. Aktivieren Sie **Nicht wiederholen**, wenn die Nachricht nur einmal gesendet werden soll. Prüfen Sie Empfänger und Timing und wählen Sie dann **Speichern**.

<figure><img src="../../../../.gitbook/assets/dbdc-639-example-form-de-20261011.png" alt="Ausgefüllte Benachrichtigungsregel für Invoice, Ready for validation, zehn Minuten Verzögerung und der zugewiesene Benutzer oder die Gruppe"><figcaption><p>Die Beispielregel im Bearbeitungsdialog. Ihre Werte zeigen, wann und an wen die Benachrichtigung gesendet wird.</p></figcaption></figure>

Die Regel erscheint nun in der Liste. Prüfen Sie Name, Dokumenttyp, Status, Verzögerung und Empfänger, bevor Sie eine Regel aktivieren. Eine Regel, die nicht aktiv ist, zeigt in ihrem **Actions**-Menü **Aktivieren** an.

<figure><img src="../../../../.gitbook/assets/dbdc-639-example-list-de-20261011.png" alt="Liste der E-Mail-Benachrichtigungen mit der Beispielregel für Invoice"><figcaption><p>Die Regel erscheint in der Liste.</p></figcaption></figure>

## Regel bearbeiten, aktivieren oder löschen

Öffnen Sie das **Actions**-Menü der Zeile. **Bearbeiten** öffnet die Regel mit ihren aktuellen Werten. **Aktivieren** schaltet eine inaktive Regel ein; eine aktive Regel bietet stattdessen **Deaktivieren** an. **Logs** öffnet den Benachrichtigungsverlauf der Regel: Für jede Benachrichtigung listet er Dokumentname, Auslösezeitpunkt, Empfänger und Status auf, sodass Sie prüfen können, ob und wann für ein Dokument eine E-Mail gesendet wurde. **Löschen** entfernt die Regel nach einer Bestätigung. Prüfen Sie Empfänger und Timing, bevor Sie eine Regel aktivieren oder ändern: Eine kurze Verzögerung in Kombination mit **Wiederholen** kann zu vielen E-Mails für dasselbe Dokument führen.

<figure><img src="../../../../.gitbook/assets/dbdc-639-example-actions-de-20261011.png" alt="Actions-Menü einer inaktiven Benachrichtigungsregel mit Bearbeiten, Aktivieren, Logs und Löschen"><figcaption><p>Die verfügbaren Aktionen hängen davon ab, ob die Regel aktiv ist.</p></figcaption></figure>

Wenn die Liste **No Record Found!** anzeigt, erstellen Sie zuerst eine Regel. Wenn die Liste **Dokumenttyp** oder die E-Mail-Vorlagen leer ist, konfigurieren Sie einen aktiven Dokumenttyp und eine passende Vorlage, bevor Sie zu diesem Formular zurückkehren.

Weitere Informationen zur Ersteinrichtung finden Sie unter [Benachrichtigungen konfigurieren](configuring-notifications.md). Wenn E-Mails nicht wie erwartet ankommen, lesen Sie [Fehlerbehebung](troubleshooting.md).
