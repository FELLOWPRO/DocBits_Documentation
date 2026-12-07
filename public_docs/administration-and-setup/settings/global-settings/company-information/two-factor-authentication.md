# Zwei-Faktor-Authentifizierung (Admin)

## Überblick

Als Administrator einer Organisation können Sie **für jedes Mitglied die Nutzung der Zwei-Faktor-Authentifizierung (2FA) verpflichtend machen**, wenn es sich mit einem Passwort anmeldet. Wenn die Anforderung aktiviert ist, wird ein Mitglied, das noch keinen zweiten Faktor eingerichtet hat, durch die Einrichtung geführt, bevor es die Anmeldung abschließen kann.

Single-Sign-On-Anmeldungen (SSO) — Google, Microsoft, SAML — sind **ausgenommen**: Ihr Identitätsanbieter erzwingt bereits seine eigene MFA, sodass die Anforderung nur Passwort-Anmeldungen betrifft.

Diese Einstellung finden Sie unter **Einstellungen → Organisation & Zugang → Unternehmensinformationen → Zwei-Faktor-Authentifizierung** und ist nur für Administratoren der Organisation verfügbar. Betroffen sind Mitglieder, die sich mit einem Passwort anmelden; Mitglieder, die sich über SSO anmelden, sind es nicht.

## Bevor Sie sie einschalten

* Öffnen Sie das Panel **MFA-Verbreitung** (siehe unten) und prüfen Sie, wie viele Mitglieder bereits einen zweiten Faktor haben. Je weniger Mitglieder einen haben, desto mehr Personen müssen sich bei der nächsten Anmeldung registrieren.
* Teilen Sie Ihrem Team vorab mit, welche Methoden zur Wahl stehen (Authenticator-App, E-Mail-Code oder Passkey) und wann die Änderung wirksam wird.
* Stellen Sie sicher, dass die Administratoren, die die Anforderung verwalten, wissen, wie sie ihren eigenen zweiten Faktor einrichten.

## MFA für Ihre Organisation verlangen

1. Gehen Sie zu **Einstellungen → Organisation & Zugang → Unternehmensinformationen**.
2. Öffnen Sie den Abschnitt **Zwei-Faktor-Authentifizierung**.
3. Aktivieren Sie **Zwei-Faktor-Authentifizierung für alle Mitglieder erzwingen** und klicken Sie auf **Speichern**.

<figure><img src="../../../../.gitbook/assets/company-two-factor-20261207-de.png" alt="Aufgeklappter Abschnitt „Zwei-Faktor-Authentifizierung“ mit dem Schalter für die Anforderung und dem Bereich „MFA-Nutzung“"><figcaption><p>Der Abschnitt „Zwei-Faktor-Authentifizierung“: der Schalter für die Anforderung und der Bereich „MFA-Nutzung“.</p></figcaption></figure>

Nach dem Speichern gilt die Anforderung für jede Passwort-Anmeldung. Ab diesem Zeitpunkt gilt:

* Ein Mitglied **mit** einem zweiten Faktor wird nach seinem Passwort wie gewohnt danach gefragt.
* Ein Mitglied **ohne** einen zweiten Faktor muss einen einrichten, bevor es eine Sitzung erhält.
* SSO-/Social-Login-Anmeldungen sind nicht betroffen.

{% hint style="warning" %}
Das Aktivieren blockiert Passwort-Anmeldungen für Mitglieder ohne zweiten Faktor, bis sie die Einrichtung abgeschlossen haben. Informieren Sie Ihr Team über die Änderung und erwägen Sie, sie außerhalb der Stoßzeiten zu aktivieren.
{% endhint %}

## MFA-Verbreitungsbericht

Unterhalb des Schalters zeigt das Panel **MFA-Verbreitung**, wie verbreitet die 2FA in Ihrer Organisation ist, bevor Sie sie erzwingen:

* den gesamten **Verbreitungsprozentsatz** und einen Fortschrittsbalken,
* wie viele Ihrer Mitglieder die 2FA aktiviert haben (z. B. *0 von 74 Mitgliedern*),
* eine Aufschlüsselung nach Faktor — **Authentifikator**, **E-Mail** und **Passkey**.

<figure><img src="../../../../.gitbook/assets/mfa-adoption-report.png" alt="Bericht zur Nutzung der Mehrfaktor-Authentifizierung"><figcaption><p>Der MFA-Verbreitungsbericht: Gesamtprozentsatz, eingerichtete Mitglieder und eine Aufschlüsselung nach Faktor.</p></figcaption></figure>

Nutzen Sie ihn, um die Bereitschaft einzuschätzen: Steigern Sie zunächst die Verbreitung und aktivieren Sie dann die Anforderung, sodass weniger Mitglieder beim Einrichtungsschritt blockiert werden.

## Was Mitglieder sehen

Ein Mitglied, das zur Einrichtung verpflichtet ist, wird bei seiner nächsten Anmeldung zur 2FA-Einrichtung geleitet und wählt eine Methode (Authenticator-App, E-Mail-Code oder Passkey). Die Schritte für Endbenutzer werden unter [Zwei-Faktor-Authentifizierung (2FA)](../../../../security/two-factor-authentication.md) beschrieben.

## Verwandte Sicherheitskontrollen

Die Anforderung ergänzt Schutzmaßnahmen, die immer gelten, sobald ein Benutzer die 2FA aktiviert hat: einmalig verwendbare Login-Codes, Begrenzungen fehlgeschlagener Versuche (ein Konto wird nach zu vielen fehlgeschlagenen Versuchen vorübergehend gesperrt) und die automatische Aufhebung vertrauenswürdiger Geräte, wenn ein Mitglied sein Passwort ändert.
