# Single Sign-On (SSO) konfigurieren

Mit Single Sign-On melden sich Ihre Benutzer mit ihrem Firmenlogin bei DocBits an, statt mit einem eigenen DocBits-Passwort. DocBits fungiert als SAML-Service-Provider (SP); Ihr Identitätsanbieter (IdP) bürgt für den Benutzer. Sie konfigurieren beide Seiten: Sie geben Ihrem IdP die DocBits-Werte, und Sie geben DocBits die Metadaten Ihres IdP.

Sie benötigen Administratorzugriff auf DocBits und auf Ihren Identitätsanbieter. Nur DocBits-Administratoren sehen die SSO-Abschnitte.

{% hint style="warning" %}
Halten Sie eine vorhandene Administrator-Anmeldung bereit, bis ein Testbenutzer sich erfolgreich über SSO angemeldet hat. Eine falsche Konfiguration kann verhindern, dass sich Benutzer anmelden.
{% endhint %}

{% hint style="success" %}
**Empfohlen:** Lassen Sie sich vom Assistenten führen. Er zeigt jeden Wert, prüft die Datei des Anbieters, wartet auf eine Test-Anmeldung und hilft Ihnen, die Anmeldung abzusichern: [SSO mit dem Einstellungs-Assistenten einrichten](set-up-sso-with-the-assistant.md).
{% endhint %}

## Ihren Identitätsanbieter wählen

| Ihr Identitätsanbieter | Anleitung |
|---|---|
| Microsoft Entra ID | [Microsoft Entra SSO](sso-configuration/azure-sso.md) |
| Infor Ming.le Portal V1 (mit Infor ERP / SAP oder einer älteren M3-Schnittstelle) | [Infor Ming.le Portal V1](sso-configuration/v1.md) |
| Infor OS Portal V2 (das neuere Infor-Portal) | [Infor OS Portal V2](sso-configuration/v2.md) |
| Ein anderer SAML-2.0-Identitätsanbieter | Folgen Sie den allgemeinen Schritten unten und der [Konfiguration des Identitätsdienstanbieters](../identity-service-provider-configuration.md) |

Wenn Sie nicht sicher sind, ob Ihr Infor-Mandant Ming.le Portal V1 oder das neuere Infor OS Portal V2 verwendet, fragen Sie vor dem Start Ihren Infor-Administrator.

## SSO-Einstellungen öffnen

Melden Sie sich als Administrator bei DocBits an und öffnen Sie **Einstellungen → System & Administration → Integration und SSO**. Die Seite hat zwei SSO-Abschnitte: **SSO-Dienstanbieter-Einstellungen** (die DocBits-Werte für Ihren IdP) und **Einstellungen des Identitätsdienstanbieters** (hier laden Sie die Metadaten Ihres IdP hoch).

<figure><img src="../../../../../.gitbook/assets/s50-dbdc-182-infor-v2-sso-settings-de.png" alt="SSO-Dienstanbieter-Einstellungen mit den schreibgeschützten Feldern Entitäts-ID, SLO URL und SSO URL, je einer Kopierschaltfläche pro Feld und den Schaltflächen Zertifikat herunterladen und Metadaten herunterladen"><figcaption><p>SSO-Dienstanbieter-Einstellungen in der deutschen Oberfläche. Organisationskennungen und Eingabewerte sind ausgeblendet. Verwenden Sie die Werte Ihrer eigenen Organisation.</p></figcaption></figure>

## Allgemeine Schritte

1. **Lesen Sie die Werte des DocBits-Service-Providers ab.** DocBits zeigt **Entitäts-ID**, **SSO URL** und **SLO URL** als schreibgeschützte Werte an. Kopieren Sie sie oder verwenden Sie die SP-Metadaten, wenn Sie die DocBits-Anwendung bei Ihrem IdP einrichten. Tragen Sie in diesen DocBits-Feldern keine Ersatzwerte ein. Die **Entitäts-ID** identifiziert den Service-Provider; die **SSO URL** ist der Endpunkt, der die SAML-Antwort empfängt (die Reply- oder ACS-URL); die **SLO URL** ist der Endpunkt für Single Logout. Verwechseln Sie SSO- und SLO-URL nicht.
2. **Laden Sie Zertifikat und Metadaten herunter, wenn Ihr IdP sie benötigt.** **Zertifikat herunterladen** und **Metadaten herunterladen** beschreiben DocBits als Service-Provider. Sie sind von den IdP-Metadaten zu unterscheiden, die Sie in Schritt 4 in DocBits hochladen.
3. **Konfigurieren Sie den IdP.** Richten Sie DocBits bei Ihrem IdP mit den Werten aus Schritt 1 oder den heruntergeladenen SP-Metadaten ein. Verwenden Sie die DocBits-Mandanten-ID, falls Ihr Anbieter sie benötigt.
4. **Laden Sie Ihre IdP-Metadaten in DocBits hoch.** Exportieren Sie die SAML-XML-Metadaten der eingerichteten Anwendung aus Ihrem IdP. Tragen Sie unter **Einstellungen des Identitätsdienstanbieters** die **Mandanten-ID** ein, wählen Sie die XML-Datei unter **Datei hochladen** aus und klicken Sie auf **Konfigurieren Sie**. Laden Sie dafür nicht die heruntergeladenen DocBits-SP-Metadaten hoch.
5. **Testen Sie.** Prüfen Sie, ob sich ein Testbenutzer über den IdP bei DocBits anmelden kann. Testen Sie Single Logout nur, wenn sowohl Ihr IdP als auch DocBits es unterstützen und es auf beiden Seiten eingerichtet ist. Eine Abmeldung von DocBits meldet den Benutzer allein nicht von allen anderen verbundenen Anwendungen ab.

## Empfehlungen

* **Halten Sie eine funktionierende Administrator-Anmeldung bereit**, während Sie SSO konfigurieren und testen, und testen Sie mit einem zugewiesenen Benutzer, bevor Sie alle umstellen.
* **Beschränken Sie Benutzer auf SSO**, sobald es funktioniert, wenn sie kein DocBits-Passwort mehr verwenden sollen. Siehe [Anmeldung nur per SSO](../../company-information/sso-only-sign-in.md).
* **Beachten Sie den Ablauf von Zertifikat und Metadaten** bei Ihrem Identitätsanbieter. Wird das Zertifikat erneuert, exportieren Sie die neuen Metadaten und importieren Sie sie erneut unter „Einstellungen des Identitätsdienstanbieters“.
* **Behandeln Sie Zertifikate und Metadaten vertraulich** und bewahren Sie sie dort auf, wo nur Administratoren sie erreichen.
* **Dokumentieren Sie Änderungen** an den SSO-Einstellungen (wer, wann, welche Metadatendatei), damit Sie bei Bedarf zur vorherigen Konfiguration zurückkehren können.

## Verwandte Seiten

* [Konfiguration des Identitätsdienstanbieters](../identity-service-provider-configuration.md)
* [Häufige Probleme beheben](../troubleshooting-common-issues.md)
