# Unternehmensinformationen

## Video-Tutorial: Unternehmen, Abonnement und Audit

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/company-subscription-audit-admin/v2/de.mp4" %}
Unternehmensinformationen, Abonnement-Plan und Audit-Protokoll in DocBits
{% endembed %}

Das Video zeigt die Unternehmensinformationen und -präferenzen, den Abonnement-Plan, die Anmeldeaktivität und das Audit-Protokoll.

<figure><img src="../../../../.gitbook/assets/company_information-de.png" alt="Seite „Unternehmensinformationen“ mit Unternehmensidentität, Adresse, rechtlichen Informationen und Kontaktfeldern"><figcaption><p>Einstellungen → Organisation & Zugang → Unternehmensinformationen.</p></figcaption></figure>

**Unternehmensinformationen** enthält die Stammdaten Ihrer Organisation und einige organisationsweite Schalter: wie DocBits Ihnen bereitgestellt wird, ob ein zweiter Anmeldefaktor erforderlich ist und ob die Assistenten verfügbar sind. Sie finden die Seite unter **Einstellungen → Organisation & Zugang → Unternehmensinformationen**. Klicken Sie auf eine Abschnittsüberschrift, um den Abschnitt ein- oder auszuklappen; beim Laden der Seite ist nur der erste Abschnitt geöffnet, und ein Dokumentations-Link-Symbol in jeder Abschnittskopfzeile führt zu dieser Seite. Die ersten beiden Abschnitte sind für alle sichtbar, die die Seite öffnen können; E-Mail-Domains, Release-Kanal, Zwei-Faktor-Authentifizierung und Assistenten werden nur Organisationsadministratoren angezeigt. Abschnitte mit einem Formular (Unternehmensinformationen, Unternehmenspräferenzen, Release-Kanal, Zwei-Faktor-Authentifizierung) haben eine eigene Schaltfläche **Speichern**; E-Mail-Domains und Assistenten speichern jede Aktion sofort.

Die Farbe der Oberfläche (App-Farbe) und der Abonnement-Plan gehören **nicht** mehr zu dieser Seite: siehe [Verwandte Einstellungen](#verwandte-einstellungen).

| Abschnitt | Was er steuert | Wo er beschrieben ist |
|---|---|---|
| Unternehmensinformationen | Name, Adresse, rechtliche Kennungen, Kontaktdaten | weiter unten |
| Unternehmenspräferenzen | Wie Datums- und Betragsangaben angezeigt werden | [Unternehmenspräferenzen](company-preferences.md) |
| E-Mail-Domains | Welche Anmeldungen dieser Organisation automatisch zugeordnet werden | weiter unten |
| Release-Kanal | Nur Hotfixes (Vesta) oder neue Funktionen nach jedem Release (Nova) | weiter unten |
| Zwei-Faktor-Authentifizierung | Einen zweiten Anmeldefaktor für alle Mitglieder verlangen | [Zwei-Faktor-Authentifizierung (Admin)](two-factor-authentication.md) |
| Anmeldung nur per SSO | Neue SSO-Benutzer auf Single Sign-On beschränken | [Anmeldung nur per SSO](sso-only-sign-in.md) |
| Assistenten | Schalter für den Einstellungsassistenten, den Validierungsassistenten und die Sprachausgabe der Erklärvideos | [Einstellungsassistent](../../settings-assistant/README.md) |

## Unternehmensinformationen

Dieser Abschnitt enthält Ihre zentralen Firmendaten, gruppiert in vier Bereiche. Nur der **Name** ist ein Pflichtfeld; bleibt er leer, erscheint „Dieses Feld ist erforderlich“.

### Unternehmensidentität

* **Name** *(Pflichtfeld)*: Der rechtliche Name Ihres Unternehmens.

### Adresse

* **Straße + Nummer**: Die Straßenadresse Ihres Unternehmens.
* **Postleitzahl**: Postleitzahl.
* **Stadt**: Name der Stadt.
* **Land**: Wählen Sie Ihr Land aus dem Dropdown-Menü.

Wenn Sie **Vereinigte Staaten** auswählen, ändern sich die Adressfelder: Statt **Postleitzahl** und **Stadt** erscheinen **Stadt**, **Bundesstaat** und **Zip Code**.

### Rechtliche Informationen

* **Unternehmens-ID**: Eine interne Kennung Ihres Unternehmens (der Tooltip am Symbol **?** lautet „Interne Unternehmenskennung“).
* **Steuer-ID**: Ihre Steueridentifikationsnummer.
* **Handelsregister-ID**: Ihre Handelsregisternummer.

### Kontakt

* **Offizielle Telefonnummer des Unternehmens**: Die primäre Telefonnummer Ihres Unternehmens.
* **E-Mail**: Die Haupt-E-Mail-Adresse für die offizielle Kommunikation. DocBits prüft das Format und zeigt „E-Mail ist ungültig“ an, wenn die Eingabe nicht wie eine E-Mail-Adresse aussieht.

Klicken Sie nach der Eingabe oder Aktualisierung von Feldern auf **Speichern**, um Ihre Änderungen zu übernehmen. Eine Meldung bestätigt, dass die Unternehmensinformationen aktualisiert wurden. Die Symbole **?** neben den rechtlichen Kennungen zeigen kurze Hinweise zum jeweiligen Feld.

## E-Mail-Domains

Organisationsadministratoren können unter **Einstellungen → Organisation & Zugang → Unternehmensinformationen → E-Mail-Domains** die Domains verwalten, die für die automatische Zuordnung zu einer Organisation verwendet werden. Wenn sich jemand mit Microsoft oder Google anmeldet und noch nicht Mitglied einer Organisation ist, kann DocBits die Person dieser Organisation zuordnen, sofern ihre E-Mail-Adresse eine der aufgeführten Domains verwendet. Eine Domain kann nur zu einer Organisation gehören.

<figure><img src="../../../../.gitbook/assets/company_email_domains-de.png" alt="Aufgeklappter Abschnitt „E-Mail-Domains“ mit leerer Domainliste, Eingabefeld und Schaltfläche „Domain hinzufügen“"><figcaption><p>Der Abschnitt „E-Mail-Domains“, bevor eine Domain hinzugefügt wurde. Geben Sie eine Firmendomain ein und wählen Sie dann Domain hinzufügen.</p></figcaption></figure>

Geben Sie im Eingabefeld nur die Domain ein, z. B. `example.com`, und wählen Sie **Domain hinzufügen** oder drücken Sie die Eingabetaste. Die erste Domain, die Sie hinzufügen, wird zur primären Domain (mit dem Badge **Primär** gekennzeichnet). Wenn mehrere Domains aufgeführt sind, ändern Sie die primäre Domain mit **Als primär festlegen** in einer anderen Zeile oder entfernen Sie eine Domain mit dem Papierkorb-Symbol (**Domain entfernen**). Es gibt keine Schaltfläche „Speichern“: Jedes Hinzufügen, Ändern und Entfernen wird sofort wirksam. Fehler erscheinen unter dem Eingabefeld: „Das ist keine gültige Domain.“, „Öffentliche E-Mail-Domains (z. B. gmail.com) können nicht zugewiesen werden.“ und „Diese Domain ist bereits einer Organisation zugewiesen.“ **Noch keine Domain hinterlegt.** bedeutet, dass für diese Organisation keine Domainregel existiert.

Prüfen Sie vor dem Hinzufügen einer Domain, welche Organisation neue Anmeldungen erhalten soll. Informationen zur Verwaltung bestehender Mitgliedschaften finden Sie unter [Benutzer](../groups-users-and-permissions/users/README.md).

## Release-Kanal

Der Abschnitt **Release-Kanal** (nur für Organisationsadministratoren) steuert, wie diese Organisation DocBits-Updates erhält. Oben zeigt er die Version, die Ihre Organisation aktuell nutzt („Diese Organisation nutzt aktuell API v…“), zusammen mit dem Kanal-Badge.

<figure><img src="../../../../.gitbook/assets/company-release-channel-20261207-de.png" alt="Aufgeklappter Abschnitt „Release-Kanal“ mit dem Versionshinweis und den Optionen Vesta und Nova"><figcaption><p>Der Abschnitt „Release-Kanal“ mit dem Versionshinweis. Vesta liefert nur Hotfixes, Nova liefert neue Funktionen nach jedem Release.</p></figcaption></figure>

| Kanal | Sie erhalten | Wählen Sie ihn, wenn |
|---|---|---|
| **Vesta** | Nur Hotfixes | die Organisation für maximale Stabilität auf einer bewährten Version bleiben soll |
| **Nova** | Neue Funktionen nach jedem Release | Sie mit jedem Release neue Funktionen nutzen möchten |

Wählen Sie einen Kanal und klicken Sie auf **Speichern**. Die Änderung wird innerhalb einer Minute wirksam, und DocBits lädt die Anwendung (einschließlich Ihrer anderen geöffneten Tabs) neu, damit sie den neuen Kanal verwendet. Die Auswahl gilt für die gesamte Organisation. Stimmen Sie sie daher mit den Personen ab, die Ihre DocBits-Prozesse betreuen, bevor Sie sie ändern. Was die einzelnen Releases enthalten, lesen Sie in den [Release Notes](../../../../overview-and-basics/release-notes/README.md).

{% hint style="warning" %}
In manchen Umgebungen ist der Kanal gesperrt. Beide Optionen sind dann ausgegraut, **Speichern** ist deaktiviert, und der Abschnitt zeigt „Der Release-Kanal ist für diese Umgebung derzeit gesperrt. Wenden Sie sich an den Support, wenn Sie wechseln möchten.“ Wenden Sie sich in diesem Fall an den DocBits-Support.
{% endhint %}

Einige Funktionen unter Erscheinungsbild (Organisations-Themes) sind nur im Nova-Kanal verfügbar; siehe [Darstellung](../../appearance.md).

## Zwei-Faktor-Authentifizierung

<figure><img src="../../../../.gitbook/assets/settings-company-mfa-20261208-de.png" alt="Abschnitt Zwei-Faktor-Authentifizierung mit dem Schalter Zwei-Faktor-Authentifizierung für alle Mitglieder erzwingen und dem Hinweis zur Ausnahme für Single Sign-on"><figcaption><p>Hier legen Organisationsadministratoren fest, ob Mitglieder bei der Anmeldung mit Passwort einen zweiten Faktor benötigen.</p></figcaption></figure>

Im Abschnitt **Zwei-Faktor-Authentifizierung** kann ein Organisationsadministrator verlangen, dass jedes Mitglied eine Passwort-Anmeldung mit einem zweiten Faktor bestätigt. Anmeldungen per Single Sign-on (SSO) sind ausgenommen, weil der Identitätsanbieter MFA bereits erzwingt. Das Panel **MFA-Nutzung** zeigt, wie viele Mitglieder bereits einen zweiten Faktor verwenden. Wenn Sie die Anforderung einschalten, werden Passwort-Anmeldungen für Mitglieder ohne zweiten Faktor blockiert, bis sie ihn eingerichtet haben; bei der nächsten Anmeldung werden sie durch die Einrichtung geführt. Lesen Sie zuerst [Zwei-Faktor-Authentifizierung (Admin)](two-factor-authentication.md).

## Assistenten

Der Abschnitt **Assistenten** (nur für Organisationsadministratoren) hat drei Schalter. Jeder Schalter speichert sofort, wenn Sie ihn ändern, und zeigt eine Bestätigungsmeldung; es gibt keine Schaltfläche „Speichern“.

| Schalter | Was er bewirkt | Standard |
|---|---|---|
| **Einstellungsassistent** (*Einstellungsassistent aktivieren*) | Ein Chat im Einstellungsbereich, der die Konfiguration Ihrer Organisation liest und Fragen dazu beantwortet. Eine Änderung erfolgt erst, nachdem ein Administrator eine Vorschau bestätigt hat. | Aus |
| **Validierungsassistent** (*Validierungsassistent aktivieren*) | Ein Chat in der Dokumentvalidierung, der erklärt, welche Felder das geöffnete Dokument blockieren und warum. Jeder Benutzer, der ein Dokument öffnen kann, kann ihn nutzen; er kann weder Einstellungen noch Werte ändern. | Aus |
| **Sprachausgabe für Erklärvideos** (*Sprachausgabe für Erklärvideos*) | Lässt die Erklärungen des Validierungsassistenten gesprochen wiedergeben. Ist der Schalter aus, werden die Erklärungen stumm mit Untertiteln abgespielt. | Ein, der Schalter lässt sich aber nur ändern, solange der Validierungsassistent eingeschaltet ist („Aktivieren Sie den Validierungsassistenten, um diese Einstellung zu ändern.“) |

Siehe [Einstellungsassistent](../../settings-assistant/README.md).

<figure><img src="../../../../.gitbook/assets/company-assistants-20261207-de.png" alt="Aufgeklappter Abschnitt „Assistenten“ mit den Schaltern Einstellungs-Assistent, Validierungs-Assistent und Sprachausgabe für Erklärvideos"><figcaption><p>Der Abschnitt „Assistenten“ mit seinen drei Schaltern.</p></figcaption></figure>

## Verwandte Einstellungen

* **Unternehmenspräferenzen** (Datumsmuster und Betragsformat): [Unternehmenspräferenzen](company-preferences.md).
* **App-Farbe** (die Primärfarbe der Oberfläche) gehört zu **Einstellungen → Organisation & Zugang → Darstellung**: [App-Farbe festlegen](defining-app-color-in-company-settings.md) und [Darstellung](../../appearance.md).
* **Abonnement-Plan und Nutzung** haben unter **Einstellungen → Abonnement-Plan** (`/settings/subscriptions`) eine eigene Seite: [Abonnement-Plan](../subscription-plan/README.md).

**Welche Organisation ist aktiv?** · [Betrieb und Übergabe](../../../../practice/50-cases.md#set-9)
