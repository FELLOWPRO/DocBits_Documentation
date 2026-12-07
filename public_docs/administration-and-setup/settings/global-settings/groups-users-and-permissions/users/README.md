# Benutzer

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/users/v1/de.mp4" %}

<figure><img src="../../../../../.gitbook/assets/users-list-20261207-de.png" alt="Benutzerliste in den Einstellungen mit den Spalten Name, E-Mail, Letzte Anmeldung, Admin, System Admin, Aktiv und Aktionen; Namen und E-Mail-Adressen sind Platzhalter"><figcaption><p>Einstellungen → Organisation &#x26; Zugang → Benutzer. Namen und E-Mail-Adressen sind Platzhalter.</p></figcaption></figure>

Auf der Seite „Benutzer“ verwalten Administratoren die Personen, die in Ihrer DocBits-Organisation arbeiten: Sie fügen Benutzer hinzu, erteilen oder entziehen Administratorrechte und schalten Konten ab, wenn jemand ausscheidet. Sie öffnen die Seite unter **Einstellungen → Organisation & Zugriff → Benutzer**. Wer welche Dokumente sehen darf, wird hier nicht entschieden, sondern über [Gruppen und Berechtigungen](../groups-and-permissions/README.md).

## Benutzerliste

Die Benutzertabelle zeigt die folgenden Spalten an:

| Spalte | Beschreibung |
|--------|-------------|
| **Name** | Der vollständige Name des Benutzers. |
| **E-Mail** | Die E-Mail-Adresse des Benutzers, die als Anmeldekennung verwendet wird. |
| **Letzte Anmeldung** | Datum und Uhrzeit der letzten Anmeldung des Benutzers. Die Spalte lässt sich nicht sortieren. |
| **Administrator** | Kontrollkästchen für Administratorrechte. Admins haben Zugriff auf alle Einstellungen und können andere Benutzer verwalten. Sie können es direkt in der Liste aktivieren oder deaktivieren; die Änderung wird **sofort** und ohne Rückfrage gespeichert (eine kurze Meldung bestätigt sie). |
| **System-Administrator** | Kontrollkästchen, das den einzigen System Admin der Organisation kennzeichnet – das Konto, das DocBits für automatische Aktionen im Hintergrund nutzt (etwa für automatische Importe und Exporte). Ein System Admin verfügt zusätzlich immer über Admin-Rechte. In der Liste nur lesbar. Den Unterschied zwischen Admin und System Admin finden Sie unter [Admin-Privilegien](admin-privileges.md#admin-vs-system-admin). |
| **Aktiv** | Zeigt an, ob das Benutzerkonto derzeit aktiv ist (in der Liste nur lesbar). Inaktive Benutzer können sich nicht anmelden. Ändern Sie dies mit **Konto aktiv** im Bearbeitungsdialog. |
| **Aktionen** | Zeilenmenü mit **Bearbeiten** und **Löschen**. Ein Klick auf eine Zeile öffnet die Detailseite des Benutzers, die zusätzlich **Set-Password-Mail erneut senden** anbietet. Siehe [Benutzerdetails ändern](modifying-user-details.md). |

Verwenden Sie die **Suchleiste** am oberen Rand, um Benutzer nach Vorname, Nachname oder E-Mail-Adresse zu finden (nicht nach ID). Die Liste aktualisiert sich nach einer kurzen Eingabepause oder sofort mit der Eingabetaste. Die übrigen Spalten lassen sich per Klick auf die Überschrift sortieren und per Ziehen neu anordnen; DocBits merkt sich die Reihenfolge in Ihrem Browser. Die Liste hat keine Seitenaufteilung.

## Anmeldeverlauf

Die Seite „Benutzer“ selbst zeigt nur das Datum der letzten Anmeldung. Den vollständigen Verlauf erfolgreicher und fehlgeschlagener Anmeldungen finden Sie unter **Einstellungen → System & Administration → Aktivität & Audit** auf dem Reiter **Anmeldungen**. Siehe [Anmelde-Analyse](login-analytics.md).

## Einen neuen Benutzer hinzufügen

1. Klicken Sie oben rechts auf die Schaltfläche **Benutzer hinzufügen**.
2. Füllen Sie den Dialog aus:
   * **Vorname** und **Nachname**: Der vollständige Name des Benutzers. Der Nachname ist erforderlich.
   * **E-Mail**: Wird als Anmeldekennung und für Benachrichtigungen verwendet. Es muss eine gültige E-Mail-Adresse sein, und sie lässt sich später nicht ändern. Ist die Adresse bereits vergeben, zeigt DocBits einen Fehler an.
   * **Administrator** und **System-Administrator**: Aktivieren Sie **Administrator**, um Administratorrechte zu erteilen. Lassen Sie beides deaktiviert für einen Standardbenutzer. Mit **System-Administrator** werden automatisch auch Admin-Rechte vergeben.
3. Klicken Sie auf **Speichern**, um das Benutzerkonto anzulegen. Der neue Benutzer erhält eine E-Mail mit einem Link, über den er auf der Seite **Passwort festlegen** sein erstes Passwort setzt. Kommt die E-Mail nicht an, öffnen Sie den Benutzer und verwenden Sie **Set-Password-Mail erneut senden**. Siehe [Erste Schritte und Anmeldung](../../../../../end-user-and-partner-section/end-user-section/getting-access-and-signing-in.md#erstes-passwort-fur-vom-administrator-angelegte-konten).

<figure><img src="../../../../../.gitbook/assets/users-add-dialog-20261207-de.png" alt="Dialog Benutzer hinzufügen mit den Feldern Vorname, Nachname und E-Mail und den Optionen Administrator und System-Administrator"><figcaption><p>Der Dialog „Benutzer hinzufügen“.</p></figcaption></figure>

Es gibt kein Feld für einen Benutzernamen oder ein Passwort: Der Benutzer meldet sich mit der E-Mail-Adresse an und setzt das Passwort über den Link in der E-Mail.

> **Hinweis:** Jede Organisation kann nur einen System Admin haben, und mit der Auswahl werden automatisch auch Admin-Rechte vergeben. Sie können ihn auch später im Dialog **Benutzer bearbeiten** setzen oder entfernen, nicht jedoch für Ihr eigenes Konto. Wann Sie ihn verwenden sollten, erfahren Sie unter [Admin-Privilegien](admin-privileges.md#admin-vs-system-admin).

## Nächste Schritte

* Einen Benutzer ändern oder entfernen: [Benutzerdetails ändern](modifying-user-details.md).
* Festlegen, was der Benutzer sehen und tun darf: [Gruppen und Berechtigungen](../groups-and-permissions/README.md).
* Die Rollen verstehen: [Admin-Privilegien](admin-privileges.md).
