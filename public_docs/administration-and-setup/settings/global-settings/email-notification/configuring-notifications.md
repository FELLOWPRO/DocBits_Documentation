# E-Mail-Benachrichtigungen konfigurieren

E-Mail-Benachrichtigungen können Empfänger informieren, wenn ein Dokument einen ausgewählten Status erreicht. Bevor Sie eine Benachrichtigung anlegen, stellen Sie sicher, dass für den gewünschten Dokumenttyp eine [E-Mail-Vorlage](../e-mail-templates.md) existiert.

{% embed url="https://youtu.be/R5IrCpiP__4" %}
{% endembed %}

## Die Benachrichtigungsliste öffnen

Wählen Sie in den **Einstellungen** **Kommunikation & Benachrichtigungen → E-Mail-Benachrichtigung**. Die Liste zeigt vorhandene Regeln mit Dokumenttyp, Status, Priorität, Verzögerung, Empfänger und letzter Änderung. Mit **Neu** legen Sie eine Regel an.

<figure><img src="../../../../.gitbook/assets/settings-notifications-list-20261208-de.png" alt="E-Mail-Benachrichtigungen mit der Schaltfläche Neu und den Spalten Dokumenttyp, Unterorganisation, Status, Priorität, Verzögerung und Empfänger"><figcaption><p>Die Schaltfläche Neu öffnet das Formular für eine Benachrichtigung.</p></figcaption></figure>

## Eine Regel einrichten

Der Dialog **Neu** enthält die folgenden Bedienelemente:

| Bedienelement | Was Sie eingeben |
| --- | --- |
| **Name** | Ein Name, den Sie in der Benachrichtigungsliste wiedererkennen. Verwenden Sie Buchstaben, Ziffern und Leerzeichen. |
| **Dokumenttyp** | Der Dokumenttyp, für den die Regel gilt. Wählen Sie ihn vor der Vorlage aus. |
| **Unterorganisation** | Wählen Sie die Unterorganisation, für die die Regel gelten soll, wenn das Auswahlfeld angezeigt wird. |
| **E-Mail-Vorlage auswählen** | Eine Vorlage für den gewählten Dokumenttyp. Die Auswahl steht erst zur Verfügung, wenn passende Vorlagen geladen sind. |
| **Status** | Der Dokumentstatus, der die Benachrichtigung auslöst. |
| **Priorität** | **Niedrig**, **Mittel** oder **Hoch**. Der Wert wird mit der Regel gespeichert und in der Spalte **Priorität** der Benachrichtigungsliste angezeigt, damit Sie dringende von routinemäßigen Regeln unterscheiden können. |
| **Zeiteinheit** und **Verzögerung** | Wie lange vor dem Senden gewartet wird. Die Zeiteinheit ist Minuten, Stunden oder Tage. Die E-Mail wird nur gesendet, wenn der Dokumentstatus nach der Verzögerung noch unverändert ist. Bei Minuten muss die Verzögerung mindestens fünf betragen; geben Sie eine ganze Zahl ein. |
| **Nicht wiederholen / Wiederholen** | Schalten Sie **Wiederholen** ein, wenn die Benachrichtigung erneut gesendet werden soll, solange die Bedingung gilt, zum Beispiel als Erinnerung an ein Dokument, das im Status bleibt. |
| **E-Mail an zugewiesenen Benutzer/Gruppe senden** | Senden an den zugewiesenen Empfänger des Dokuments statt an eine feste Adresse. Dadurch wird **E-Mail-Adresse** ausgeblendet. |
| **E-Mail-Adresse** | Geben Sie eine gültige Adresse ein, wenn die Option für den zugewiesenen Empfänger ausgeschaltet ist. |
| **Benachrichtigung bei Neuzuweisung erneut senden** | Erneut senden, wenn das Dokument einer anderen Person zugewiesen wird, damit auch der neue Bearbeiter informiert wird. |

<figure><img src="../../../../.gitbook/assets/settings-notifications-create-20261208-de.png" alt="Dialog für eine neue E-Mail-Benachrichtigung mit Dokumenttyp, Unterorganisation, Vorlage, Status, Priorität, Verzögerung und Empfänger"><figcaption><p>Wählen Sie zuerst den Dokumenttyp und gegebenenfalls die Unterorganisation. Danach wählen Sie die Vorlage und legen Auslöser und Empfänger fest.</p></figcaption></figure>

Ist **E-Mail an zugewiesenen Benutzer/Gruppe senden** ausgewählt, verschwindet das Feld **E-Mail-Adresse**. Der Wiederholungsschalter wechselt seine Beschriftung von **Nicht wiederholen** zu **Wiederholen**.

Wählen Sie **Speichern**, um die Regel zur Liste hinzuzufügen, oder **Abbrechen**, um den Entwurf zu verwerfen. Bietet **E-Mail-Vorlage auswählen** keine Auswahl, legen Sie zuerst eine Vorlage für den gewählten Dokumenttyp an und kehren Sie dann zu diesem Dialog zurück.

## Tipps für gute Benachrichtigungsregeln

* **Wählen Sie Auslöser sorgfältig.** Legen Sie Regeln nur für Status an, bei denen jemand handeln muss, damit Empfänger nicht mit E-Mails überflutet werden.
* **Setzen Sie Verzögerung und Wiederholung sparsam ein.** Eine kurze Verzögerung zusammen mit **Wiederholen** kann viele E-Mails für dasselbe Dokument auslösen. Beginnen Sie mit einer längeren Verzögerung und verkürzen Sie sie bei Bedarf.
* **Bevorzugen Sie den zugewiesenen Benutzer oder die zugewiesene Gruppe** gegenüber einer festen E-Mail-Adresse, damit Zuständigkeitswechsel keine Änderung der Regel erfordern.
* **Halten Sie feste Adressen aktuell**, wenn Sie **E-Mail-Adresse** verwenden, zum Beispiel nach Personalwechseln.
* **Testen Sie jede neue Regel** mit einem Testdokument im gewählten Status und prüfen Sie das Ergebnis in den [Logs der Regel](managing-notifications.md).
