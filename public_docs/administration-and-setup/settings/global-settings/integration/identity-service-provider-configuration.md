# Identitätsanbieter konfigurieren

Die **Einstellungen des Identitätsdienstanbieters** teilen DocBits mit, welcher Identitätsanbieter (IdP) Ihre Benutzer anmeldet. Konfigurieren Sie sie, nachdem Sie DocBits bei Ihrem IdP registriert haben, denn die hier benötigte IdP-Metadatendatei steht erst dann zur Verfügung. Der Abschnitt gilt für jeden SAML-Anbieter, zum Beispiel Microsoft Entra ID oder Infor OS Portal.

**Wo:** Einstellungen → System & Administration → Integration und SSO → Einstellungen des Identitätsdienstanbieters. Sie benötigen Administratorzugriff.

<figure><img src="../../../../.gitbook/assets/image (83).png" alt="Einstellungen des Identitätsdienstanbieters mit dem Feld Mandanten-ID, der Zeile Datei hochladen mit Import-Schaltfläche und der Schaltfläche Konfigurieren Sie"><figcaption><p>Einstellungen des Identitätsdienstanbieters: Mandanten-ID, Metadatendatei und Konfigurieren.</p></figcaption></figure>

## Felder

| Feld | Was Sie eintragen |
| --- | --- |
| **Mandanten-ID** | Die Mandantenkennung Ihres Identitätsanbieters, zum Beispiel die Microsoft-Mandanten-ID oder die Infor-Mandanten-ID. |
| **Datei hochladen** | Die SAML-Metadaten-XML, die Sie aus Ihrem Identitätsanbieter exportiert haben. Wählen Sie die Datei mit **Import** aus. |
| **Konfigurieren Sie** | Lädt die Datei zusammen mit der Mandanten-ID hoch und speichert die Konfiguration. |

## Schritte

1. Registrieren Sie DocBits bei Ihrem Identitätsanbieter mit den Werten aus den **SSO-Dienstanbieter-Einstellungen** (Entitäts-ID, SSO URL, SLO URL oder die heruntergeladenen Service-Provider-Metadaten).
2. Exportieren Sie die SAML-Metadaten-XML des Identitätsanbieters.
3. Tragen Sie in DocBits die **Mandanten-ID** ein, wählen Sie die XML-Datei mit **Import** aus und wählen Sie **Konfigurieren Sie**. Eine Mandanten-ID allein genügt nicht; wählen Sie die Datei aus, bevor Sie **Konfigurieren Sie** wählen.
4. Testen Sie die Anmeldung mit einem zugewiesenen Benutzer.

Laden Sie hier nicht die DocBits-Service-Provider-Metadaten hoch. Sie beschreiben DocBits, nicht Ihren Identitätsanbieter.

{% hint style="warning" %}
Eine falsche Mandanten-ID oder Metadatendatei kann verhindern, dass sich Benutzer über SSO anmelden. Halten Sie beim Konfigurieren und Testen eine Administratorsitzung offen und testen Sie mit einem Benutzer, bevor Sie alle informieren.
{% endhint %}

Die vollständigen Anleitungen finden Sie unter [Microsoft Entra SSO](configuring-single-sign-on-sso/sso-configuration/azure-sso.md) und [Infor OS Portal V2](configuring-single-sign-on-sso/sso-configuration/v2.md). Allgemeine Hinweise stehen unter [Single Sign-On (SSO) konfigurieren](configuring-single-sign-on-sso/README.md) und [Häufige Probleme beheben](troubleshooting-common-issues.md).
