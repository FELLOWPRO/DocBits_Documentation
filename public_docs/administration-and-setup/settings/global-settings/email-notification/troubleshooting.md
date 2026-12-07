# Fehlerbehebung

Wenn eine erwartete E-Mail nicht ankommt, gehen Sie die folgende Tabelle durch. Prüfen Sie zuerst die Regel, dann das Dokument, dann den Empfänger.

| Symptom | Wahrscheinliche Ursache | Was zu tun ist |
| --- | --- | --- |
| Überhaupt keine E-Mail | Die Regel ist nicht aktiv. | Öffnen Sie unter **Einstellungen → Kommunikation & Benachrichtigungen → E-Mail-Benachrichtigung** das **Actions**-Menü der Regel und wählen Sie **Aktivieren**. |
| Keine E-Mail für ein Dokument | Das Dokument hat den Status der Regel nie erreicht, oder sein Typ weicht vom Typ der Regel ab. | Vergleichen Sie Status und Dokumenttyp des Dokuments mit der Regel. |
| E-Mail kommt später als erwartet | Die Verzögerung der Regel ist noch nicht abgelaufen. Die Mindestverzögerung beträgt fünf Minuten. | Prüfen Sie **Zeiteinheit** und **Verzögerung** der Regel. |
| Keine E-Mail, obwohl die Verzögerung abgelaufen ist | Der Dokumentstatus hat sich vor Ablauf der Verzögerung geändert. Die E-Mail wird nur gesendet, wenn der Status nach der Verzögerung unverändert ist. | Öffnen Sie die **Logs** der Regel, um zu sehen, welche Benachrichtigungen ausgelöst wurden. |
| Die Vorlage lässt sich in der Regel nicht auswählen | Für den Dokumenttyp gibt es keine E-Mail-Vorlage. | Legen Sie unter **Einstellungen → Kommunikation & Benachrichtigungen → E-Mail-Vorlagen** eine Vorlage für den Dokumenttyp an und kehren Sie dann zur Regel zurück. Siehe [E-Mail-Vorlagen](../e-mail-templates.md). |
| Der Empfänger erhält die E-Mail nicht | **E-Mail an zugewiesenen Benutzer/Gruppe senden** ist eingeschaltet, aber dem Dokument ist niemand zugewiesen, oder die feste E-Mail-Adresse ist falsch. | Prüfen Sie die Zuweisung des Dokuments oder die **E-Mail-Adresse** der Regel. Bitten Sie den Empfänger außerdem, den Spam-Ordner zu prüfen. |
| Zu viele E-Mails | **Wiederholen** ist mit einer kurzen Verzögerung eingeschaltet. | Wechseln Sie zu **Nicht wiederholen** oder verlängern Sie die Verzögerung. |

## Logs prüfen

Öffnen Sie das **Actions**-Menü der Regel und wählen Sie **Logs**. Das Log listet Dokumentname, Auslösezeitpunkt, Empfänger und Status jeder Benachrichtigung auf. Erscheint das Dokument nicht im Log, wurde die Regel für dieses Dokument nicht ausgelöst. Erscheint es, wurde die E-Mail ausgelöst, und der nächste Schritt ist die Prüfung von Empfängeradresse und Spam-Ordner.
