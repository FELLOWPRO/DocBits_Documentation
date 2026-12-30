---
description: >-
  Der Einstellungs-Assistent führt Sie durch die SSO-Einrichtung: Werte,
  Dateien, eine echte Test-Anmeldung und auf Wunsch danach eine strengere
  Anmeldung.
---

# SSO mit dem Einstellungs-Assistenten einrichten

Der Einstellungs-Assistent führt Sie Schritt für Schritt durch die Einrichtung von Single Sign-On (SSO). Er zeigt die DocBits-Werte, die Sie bei Ihrem Identitätsanbieter brauchen, prüft die Datei, die Sie von dort erhalten, wartet auf eine echte Test-Anmeldung und bietet danach an, die Anmeldung abzusichern. Schritte, die Sie beim Anbieter ausführen, bestätigen Sie. DocBits ändert nichts ohne Ihren Klick.

Sie möchten es lieber von Hand machen? Siehe [Single Sign-On (SSO) konfigurieren](README.md).

## Bevor Sie beginnen

* Sie sind Administrator Ihrer Organisation in DocBits.
* Sie oder eine Kollegin oder ein Kollege haben Administratorzugriff auf den Identitätsanbieter: Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID oder einen anderen SAML-2.0-Anbieter.
* Sie haben einen Testbenutzer mit **derselben E-Mail-Adresse** in DocBits und beim Anbieter.

## Die Einrichtung starten

Öffnen Sie den Einstellungs-Assistenten und fragen Sie zum Beispiel:

* „Richte SSO für uns mit Infor ein“
* „Wie verbinde ich Infor SSO?“
* „Benutzer sollen sich nur noch per SSO anmelden“

Klicken Sie dann unter der Antwort auf **SSO geführt einrichten**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-chat-20261223-de.png" alt="Antwort des Einstellungs-Assistenten auf eine SSO-Frage mit der Schaltfläche SSO geführt einrichten"><figcaption><p>Der Assistent bietet die geführte Einrichtung unter seiner Antwort an.</p></figcaption></figure>

Sie können auch **Einstellungen → System & Administration → Integration und SSO** öffnen und auf **SSO mit dem Assistenten einrichten** klicken. Am schnellsten geht es so: Geben Sie im Chat `/sso` ein, dann öffnet sich die Einrichtung sofort.

Der Assistent bittet Sie zu bestätigen, was Sie beim Anbieter erledigt haben, und markiert jeden fertigen Schritt mit einem Häkchen. Klicken Sie auf einen fertigen Schritt, um ihn noch einmal anzusehen. Sie können jederzeit aufhören: Der Assistent macht dort weiter, wo Sie waren.

{% hint style="info" %}
Wenn Sie _Die SSO-Einrichtung ist für diese Organisation noch nicht verfügbar_ sehen, nutzen Sie die [Anleitung von Hand](README.md).
{% endhint %}

## Beispiel: Infor OS Portal V2 verbinden

In diesem Beispiel ist Anna die Administratorin einer Demofirma und Ben der Testbenutzer.

### 1. Den Anbieter wählen

Wählen Sie **Infor OS Portal V2** und klicken Sie auf **Weiter**. Alle folgenden Schritte, Feldnamen und Menüpfade hängen von dieser Auswahl ab.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-provider-20261223-de.png" alt="Anbieterauswahl mit Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID und einem anderen SAML-Anbieter"><figcaption><p>Wählen Sie den Identitätsanbieter Ihrer Organisation.</p></figcaption></figure>

### 2. Die Werte aus DocBits holen

Der Assistent zeigt **Entity-ID**, **SSO-URL** und **SLO-URL** Ihrer Organisation und bietet das Zertifikat und die Metadaten als Dateien an.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-values-20261223-de.png" alt="DocBits-Werte mit Entity-ID, SSO-URL und SLO-URL und den Links Zertifikat herunterladen und Metadaten herunterladen"><figcaption><p>Die DocBits-Werte und Dateien für Ihren Anbieter.</p></figcaption></figure>

### 3. DocBits in Infor anlegen

Der Assistent nennt den Menüpfad in Infor und führt jedes Feld mit seinem Wert auf. Kopieren Sie jeden Wert in das Feld mit demselben Namen und verwenden Sie das heruntergeladene Zertifikat als **Signing Certificate**. Ist der Dienstanbieter in Infor gespeichert, klicken Sie auf **Ja, angelegt**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-register-20261223-de.png" alt="Tabelle mit den Infor-Feldern, dem DocBits-Wert für jedes Feld und Kopierschaltflächen, der Hilfetext ist geöffnet"><figcaption><p>Jedes Infor-Feld mit seinem DocBits-Wert. <strong>Ich brauche Hilfe</strong> öffnet eine Erklärung.</p></figcaption></figure>

{% hint style="info" %}
Feldnamen und Menüpfade stehen auf Englisch da, weil der Anbieter sie so verwendet. Unter jedem Feld lesen Sie, was es bedeutet.
{% endhint %}

### 4. Die Metadaten in Infor exportieren

Öffnen Sie in Infor den gespeicherten Dienstanbieter und wählen Sie **View → Export SAML Metadata**. Speichern Sie die Datei und klicken Sie auf **Ja, exportiert**.

### 5. Die Metadaten in DocBits hochladen

Geben Sie die **Tenant-ID** ein und wählen Sie die Datei aus Schritt 4. DocBits prüft die Datei und zeigt den Aussteller, die Anmeldeadresse und das Ablaufdatum des Zertifikats. Wenn alles stimmt, klicken Sie auf **Metadaten speichern**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-upload-20261223-de.png" alt="Ergebnis der Dateiprüfung mit Aussteller, Anmeldeadresse und Ablaufdatum des Zertifikats und der Schaltfläche Metadaten speichern"><figcaption><p>DocBits prüft die Datei, bevor Sie sie speichern.</p></figcaption></figure>

Haben Sie die falsche Datei gewählt, sagt der Assistent es Ihnen. Am häufigsten wird die DocBits-Datei aus Schritt 2 verwechselt:

<figure><img src="../../../../../.gitbook/assets/sso-assistant-wrong-file-20261223-de.png" alt="Meldung, dass die gewählte Datei die DocBits-Datei aus Schritt 2 ist und die Metadaten des Anbieters gebraucht werden"><figcaption><p>Hier wurde die DocBits-Datei statt der Infor-Datei gewählt.</p></figcaption></figure>

Mit **Rückgängig** können Sie das Hochladen 15 Minuten lang zurücknehmen.

### 6. SSO-Domain

Die SSO-Domain ist der Teil der E-Mail-Adressen Ihrer Benutzer nach dem @, zum Beispiel _firma.de_. **DocBits trägt sie ein und bestätigt sie**, der Schritt hält Sie also nicht auf. Fehlt die Domain, wenden Sie sich an den DocBits-Support.

### 7. Den Testbenutzer zuweisen

Geben Sie Ben in Infor Zugriff auf DocBits und klicken Sie auf **Ja, zugewiesen**.

### 8. Die Anmeldung testen

Kopieren Sie den Anmeldelink und öffnen Sie ihn in einem **privaten Fenster**, damit Ihre eigene Sitzung offen bleibt. Ben meldet sich mit der Firmenanmeldung an. Der Assistent erkennt die Anmeldung von selbst.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-test-20261223-de.png" alt="Testschritt mit dem Anmeldelink und dem Hinweis, dass der Assistent auf die Test-Anmeldung wartet"><figcaption><p>Der Assistent wartet auf eine echte Anmeldung.</p></figcaption></figure>

Kommt innerhalb von fünf Minuten keine Anmeldung an, nennt der Assistent die üblichen Ursachen. Siehe [Wenn der Test nicht klappt](#wenn-der-test-nicht-klappt).

### 9. Die Portal-Kachel anlegen (optional)

Nur bei Infor OS Portal V2: Legen Sie DocBits als Kachel an. Verwenden Sie die normale DocBits-Adresse, nicht die SSO-URL. Brauchen Sie keine Kachel, klicken Sie auf **Weiter (angelegt oder nicht nötig)**.

### 10. Das Ergebnis bestätigen

Der Assistent zeigt, wer sich wann angemeldet hat. Stimmt das, klicken Sie auf **Ja, passt**. SSO ist damit eingerichtet.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-confirm-20261223-de.png" alt="Bestätigung, dass SSO funktioniert, mit dem Namen des Testbenutzers und dem Zeitpunkt der Anmeldung"><figcaption><p>Die Test-Anmeldung ist angekommen.</p></figcaption></figure>

## Die Anmeldung absichern

Nach der Bestätigung bietet der Assistent vier Punkte an. Jeder ist freiwillig.

| Punkt | Wirkung |
|---|---|
| **Notfall-Admins** | Zeigt, welche Administratoren sich weiter mit Passwort anmelden können. Mindestens einer muss bleiben, damit Sie DocBits auch erreichen, wenn Ihr Anbieter ausfällt. |
| **Nur noch SSO** | Die ausgewählten Benutzer können kein Passwort mehr verwenden. |
| **Neue Benutzer** | Neue Benutzer, die sich per SSO anmelden, dürfen von Anfang an nur SSO verwenden. |
| **2FA-Pflicht** | Benutzer müssen eine Zwei-Faktor-Anmeldung einrichten. |

**Beispiel.** Anna möchte, dass alle außer den Notfall-Admins nur noch SSO verwenden:

1. Unter **Nur noch SSO** klickt sie auf **Umstellen**. Die Notfall-Admins sind schon angehakt: Ein Häkchen bedeutet, dass der Benutzer sein Passwort **behält**.
2. Sie klickt auf **Vorschau**. Der Assistent führt jeden Benutzer auf, der umgestellt wird, und sagt, warum jemand nicht umgestellt werden kann, zum Beispiel weil die Person auch zu einer anderen Organisation gehört.
3. Sie klickt auf **Ja, ausführen**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-secure-20261223-de.png" alt="Die vier Punkte für eine sichere Anmeldung mit einer Vorschau, die zwei Benutzer auf Nur noch SSO umstellt"><figcaption><p>Die Vorschau nennt jeden Benutzer, bevor sich etwas ändert.</p></figcaption></figure>

{% hint style="warning" %}
Benutzer, die Sie auf „Nur noch SSO“ umstellen, werden sofort abgemeldet. Danach melden sie sich über Ihren Identitätsanbieter an.
{% endhint %}

Mit **Rückgängig** können Sie die Änderung 15 Minuten lang zurücknehmen. Später ändern Sie einzelne Benutzer wie unter [Anmeldung nur per SSO](../../company-information/sso-only-sign-in.md) beschrieben.

Am Ende zeigt der Assistent eine Zusammenfassung: was aktiv ist und was noch offen ist.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-summary-20261223-de.png" alt="SSO-Zusammenfassung mit der Zahl der Benutzer mit Nur-SSO, den Notfall-Admins und der Einstellung für neue Benutzer"><figcaption><p>Die Zusammenfassung am Ende der Einrichtung.</p></figcaption></figure>

## Unterschiede bei anderen Anbietern

| Anbieter | Was anders ist |
|---|---|
| Infor Ming.le Portal V1 | Der Menüpfad in Schritt 3 ist **User Management → Security Administration → Service Provider**. Der Kachel-Schritt entfällt. |
| Microsoft Entra ID | Sie legen eine Unternehmensanwendung mit SAML-Anmeldung an. In Schritt 4 laden Sie **Federation Metadata XML** herunter. Der Kachel-Schritt entfällt. |
| Ein anderer SAML-Anbieter | Die Feldnamen können abweichen. Suchen Sie nach „IdP metadata“ oder „SAML metadata“, um die Datei für Schritt 5 zu erhalten. |

## Wenn der Test nicht klappt

| Ursache | Was Sie tun |
|---|---|
| SSO-URL und SLO-URL sind vertauscht | Vergleichen Sie beide Felder beim Anbieter mit Schritt 3. |
| Die falsche Datei wurde hochgeladen | Klicken Sie auf **Andere Metadaten-Datei hochladen** und wählen Sie die Datei des Anbieters. |
| Die E-Mail-Adresse weicht ab | Verwenden Sie für den Benutzer in DocBits und beim Anbieter dieselbe Adresse. |
| Der Benutzer ist nicht zugewiesen | Geben Sie dem Benutzer beim Anbieter Zugriff auf DocBits. |

## Verwandte Seiten

* [Single Sign-On (SSO) konfigurieren](README.md)
* [Anmeldung nur per SSO](../../company-information/sso-only-sign-in.md)
* [Einstellungs-Assistent: Was der Chat kann](../../../settings-assistant/settings-assistant-chat.md)
