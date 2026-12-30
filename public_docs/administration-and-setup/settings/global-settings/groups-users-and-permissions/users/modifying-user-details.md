# Benutzerdetails bearbeiten

Auf dieser Seite ändern Sie Daten oder Rechte eines Benutzers, schalten ein Konto ab, wenn jemand ausscheidet, oder entfernen einen Benutzer endgültig. Sie benötigen Administratorrechte. Öffnen Sie **Einstellungen → Organisation & Zugriff → Benutzer**.

<figure><img src="../../../../../.gitbook/assets/users-row-menu-20261207-de.png" alt="Benutzerliste mit geöffnetem Zeilenmenü Aktionen, das Bearbeiten und Löschen anbietet"><figcaption><p>Einstellungen → Organisation &#x26; Zugang → Benutzer. Klicken Sie auf eine Zeile, um den Benutzer zu öffnen, oder verwenden Sie das Menü Aktionen der Zeile mit Bearbeiten und Löschen.</p></figcaption></figure>

## Einen Benutzer bearbeiten

1. Öffnen Sie **Einstellungen → Organisation & Zugriff → Benutzer**.
2. Suchen Sie den Benutzer (verwenden Sie bei einer langen Liste die **Suchleiste**, die Name und E-Mail-Adresse durchsucht) und wählen Sie im Zeilenmenü **Bearbeiten**, oder klicken Sie auf die Zeile und verwenden Sie **Bearbeiten** auf der Detailseite.
3. Ändern Sie die Felder im Dialog **Benutzer bearbeiten**:

   | Feld | Was es bewirkt |
   |---|---|
   | **Vorname**, **Nachname** | Der Name des Benutzers, wie er in DocBits angezeigt wird. Der Nachname ist erforderlich. |
   | **E-Mail** | Nur lesbar. Die E-Mail-Adresse lässt sich nicht ändern. |
   | **Passwort** und **Passwort bestätigen** | Optional. Füllen Sie sie nur aus, wenn Sie ein neues Passwort für den Benutzer setzen möchten. Das Passwort benötigt mindestens 8 Zeichen mit einem Kleinbuchstaben, einem Großbuchstaben, einer Ziffer und einem Sonderzeichen; der Dialog zeigt, welche Regeln erfüllt sind, und warnt, wenn beide Eingaben nicht übereinstimmen. Ein hier gesetztes neues Passwort beendet die aktuellen Sitzungen des Benutzers. |
   | **Konto aktiv** | Schalten Sie es aus, um dem Benutzer die Anmeldung zu verwehren, ohne das Konto zu löschen. |
   | **Darf sich nur per SSO anmelden** | Beschränkt den Benutzer auf Ihren Identitätsanbieter und schaltet die Anmeldung mit Passwort ab. Siehe [Anmeldung nur per SSO](../../company-information/sso-only-sign-in.md). |
   | **Administrator** | Erteilt Administratorrechte: Zugriff auf alle Einstellungen und die Benutzerverwaltung. Mit **System-Administrator** wird es automatisch gesetzt. |
   | **System-Administrator** | Das einzige Konto, das DocBits für automatische Aktionen nutzt. Hat die Organisation bereits eines, lehnt DocBits ein zweites ab. Für das eigene Konto lässt sich dies nicht ändern. Siehe [Admin-Privilegien](admin-privileges.md#admin-vs-system-admin). |

   <figure><img src="../../../../../.gitbook/assets/s50-user_edit_details_form-de.png" alt="Benutzer bearbeiten mit Vorname, Nachname, Passwort und Kontostatus. Bestehende Eingabewerte sind ausgeblendet." width="300"><figcaption><p>Der Dialog Benutzer bearbeiten. Bestehende Eingabewerte sind ausgeblendet.</p></figcaption></figure>

4. Klicken Sie auf **Speichern**.

Eine Rollenänderung wirkt sich darauf aus, was der Benutzer in den Einstellungen tun darf. Wenn Sie **Administrator**-Rechte erteilen oder entziehen, prüfen Sie anschließend, ob der Benutzer weiterhin seine Arbeit erledigen kann. Welche Dokumente der Benutzer sieht, wird getrennt über [Gruppen und Berechtigungen](../groups-and-permissions/README.md) gesteuert.

## Die Detailseite des Benutzers

Ein Klick auf eine Zeile öffnet die Detailseite. Sie zeigt den Namen, ein Kennzeichen **Aktiv** oder **Inaktiv**, die E-Mail-Adresse und die letzte Anmeldung und bietet die Schaltflächen **Set-Password-Mail erneut senden**, **Bearbeiten** und **Benutzer löschen**. Darunter zeigen Karten die Kontoinformationen (Erstellungsdatum, Firma, Rolle, ob der Benutzer Admin oder System Admin ist), die Gruppen und Unterorganisationen, denen der Benutzer angehört, und die letzte Aktivität (letzte Anmeldung, wer das Konto zuletzt bearbeitet hat, Anmeldeverlauf).

<figure><img src="../../../../../.gitbook/assets/users-detail-20261207-de.png" alt="Detailseite eines Benutzers mit den Schaltflächen Set-Password-Mail erneut senden, Bearbeiten und Benutzer löschen sowie den Karten Kontoinformationen, Zugang &#x26; Mitgliedschaft und Letzte Aktivität; Name, E-Mail-Adresse und IP-Adresse sind Platzhalter"><figcaption><p>Die Detailseite eines Benutzers. Name, E-Mail-Adresse und IP-Adresse sind Platzhalter.</p></figcaption></figure>

**Set-Password-Mail erneut senden** verschickt nach einer Bestätigung einen neuen Link. Der Link ist 24 Stunden gültig; ein früherer Link bleibt gültig. DocBits erlaubt eine E-Mail pro Benutzer und Minute und sendet sie nicht für deaktivierte Konten.

## Einen Benutzer deaktivieren statt löschen

Wenn jemand das Unternehmen verlässt oder längere Zeit abwesend ist, schalten Sie **Konto aktiv** aus. Der Benutzer kann sich dann nicht mehr anmelden, und das Konto bleibt in der Liste (mit deaktiviertem Kontrollkästchen **Aktiv**), sodass Sie es später wieder einschalten können. Zugehörigkeiten zu Unterorganisationen bleiben erhalten. Bevorzugen Sie dies gegenüber dem Löschen.

## Einen Benutzer löschen

Das Löschen ist endgültig und entfernt den Benutzer aus Ihrer Organisation und allen ihren Unterorganisationen. Sie können Ihr eigenes Konto nicht löschen. DocBits warnt Sie, dass der Benutzer und alle zugewiesenen Berechtigungen dauerhaft entfernt werden und die Aktion nicht rückgängig gemacht werden kann.

1. Prüfen Sie vor dem Löschen, welche Aufgaben oder Dokumente dem Benutzer zugewiesen sind, und übergeben Sie sie einem Kollegen, damit nichts unerledigt bleibt.
2. Wählen Sie im Zeilenmenü des Benutzers **Löschen** (oder **Benutzer löschen** auf der Detailseite).
3. Bestätigen Sie mit **Benutzer löschen**.
