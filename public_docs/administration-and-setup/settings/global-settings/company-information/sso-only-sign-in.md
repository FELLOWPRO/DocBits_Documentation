# Anmeldung nur per SSO

## Überblick

Sie können einzelne Benutzer auf **Single Sign-On (SSO)** beschränken. Ein beschränkter Benutzer meldet sich über den Identitätsanbieter Ihrer Organisation an und kann kein DocBits-Passwort, keinen Passkey und keine Anmeldung über Microsoft, Google oder LinkedIn mehr verwenden.

Sie entscheiden das für jeden Benutzer einzeln. Alle anderen Benutzer behalten ihre bisherigen Anmeldewege. So erreicht mindestens ein Administrator DocBits auch dann, wenn Ihr Identitätsanbieter nicht verfügbar ist.

## Bevor Sie beginnen

* Richten Sie SAML für Ihre Organisation ein und testen Sie es mit einem Benutzer. Siehe [Single Sign-On (SSO) konfigurieren](../integration/configuring-single-sign-on-sso/README.md). Ohne SAML-Konfiguration lehnt DocBits die Beschränkung ab.
* Lieber geführt? Der Assistent begleitet Sie durch die Einrichtung und kann mehrere Benutzer auf einmal umstellen: [SSO mit dem Einstellungs-Assistenten einrichten](../integration/configuring-single-sign-on-sso/set-up-sso-with-the-assistant.md).
* Behalten Sie mindestens einen Administrator, der sich ohne SSO anmelden kann. Den letzten können Sie in DocBits nicht beschränken.
* Ihr eigenes Konto können Sie nicht beschränken, ebenso wenig einen Benutzer, der auch zu einer anderen Organisation gehört. Unterorganisationen Ihrer eigenen Organisation zählen nicht als andere Organisation.

## Einen Benutzer auf SSO beschränken

1. Gehen Sie zu **Einstellungen → Organisation & Zugang → Benutzer**.
2. Suchen Sie den Benutzer und wählen Sie im Zeilenmenü **Bearbeiten**.
3. Aktivieren Sie **Darf sich nur per SSO anmelden** und klicken Sie auf **Speichern**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-dialog-20261223-de.png" alt="Dialog Benutzer bearbeiten mit aktivierter Option Darf sich nur per SSO anmelden"><figcaption><p>Der Dialog Benutzer bearbeiten mit aktivierter Option <strong>Darf sich nur per SSO anmelden</strong>.</p></figcaption></figure>

{% hint style="warning" %}
Das Speichern beendet die laufenden Sitzungen des Benutzers. Der Benutzer muss sich neu anmelden, und zwar über Ihren Identitätsanbieter.
{% endhint %}

Die Benutzerliste kennzeichnet beschränkte Benutzer mit **Nur SSO**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-list-20261223-de.png" alt="Benutzerliste mit der Kennzeichnung Nur SSO neben dem Namen eines Benutzers"><figcaption><p>Die Kennzeichnung <strong>Nur SSO</strong> in der Benutzerliste.</p></figcaption></figure>

Um die Beschränkung aufzuheben, deaktivieren Sie die Option und speichern. Der Benutzer kann sich danach wieder mit einem Passwort anmelden.

## Neue Benutzer automatisch beschränken

DocBits kann ein Konto anlegen, wenn sich jemand zum ersten Mal über Ihren Identitätsanbieter anmeldet. So beschränken Sie diese neuen Konten von Anfang an auf SSO:

1. Gehen Sie zu **Einstellungen → Organisation & Zugang → Unternehmensinformationen**.
2. Öffnen Sie den Abschnitt **Anmeldung nur per SSO**.
3. Schalten Sie **Neue Benutzer aus der SSO-Anmeldung dürfen nur SSO verwenden** ein und klicken Sie auf **Speichern**.

<figure><img src="../../../../.gitbook/assets/company-sso-policy-20261223-de.png" alt="Abschnitt Anmeldung nur per SSO mit dem Schalter Neue Benutzer aus der SSO-Anmeldung dürfen nur SSO verwenden"><figcaption><p>Der Abschnitt Anmeldung nur per SSO in den Unternehmensinformationen.</p></figcaption></figure>

Der Schalter ändert nichts an bestehenden Benutzern.

## Was beschränkte Benutzer sehen

* Sie klicken auf der Anmeldeseite auf **Mit SSO anmelden** und geben ihre geschäftliche E-Mail-Adresse ein. DocBits leitet sie zu Ihrem Identitätsanbieter weiter.
* Bei einem Anmeldeversuch mit Passwort weist DocBits sie auf SSO hin.
* Fordern sie ein neues Passwort an, erhalten sie stattdessen eine E-Mail mit einem Link zur SSO-Anmeldung.

## Verwandte Seiten

* [Benutzerdetails bearbeiten](../groups-users-and-permissions/users/modifying-user-details.md)
* [Zwei-Faktor-Authentifizierung (Admin)](two-factor-authentication.md)
