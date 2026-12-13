---
description: Melden Sie sich über SAML-Single-Sign-On mit Microsoft Entra ID bei DocBits an.
---

# Microsoft Entra SSO

Verwenden Sie diese Anleitung, wenn sich Benutzer Ihrer Organisation über Microsoft Entra ID bei DocBits anmelden sollen. Sie benötigen einen Administrator sowohl für DocBits als auch für den Microsoft-Entra-Mandanten. Testen Sie mit einem zugewiesenen Benutzer, bevor Sie die Anmeldung für alle ändern.

## 1. Die Service-Provider-Angaben von DocBits abrufen

Öffnen Sie in DocBits **Einstellungen → System & Administration → Integration und SSO**. Wählen Sie unter **SSO-Dienstanbieter-Einstellungen** **Metadaten herunterladen**, um die XML-Metadaten des Service-Providers zu erhalten. Sie enthalten die Entitäts-ID, die URL des Assertion Consumer Service (ACS) und die URL für Single Logout, die für die Entra-Konfiguration benötigt werden. **Zertifikat herunterladen** liefert das DocBits-Zertifikat, falls Ihr Identitätsanbieter danach fragt. Verwenden Sie die Datei aus Ihrer eigenen Organisation und Umgebung; das Bild blendet organisationsspezifische Werte aus.

Die Kopierschaltflächen neben **Entitäts-ID**, **SSO URL** und **SLO URL** kopieren die angezeigten Werte. Vergleichen Sie vor der Verwendung jede vollständige Adresse mit der heruntergeladenen XML. Weicht ein Wert ab, verwenden Sie den entsprechenden Metadatenwert und melden Sie die Abweichung. Behalten Sie Schema, Host und Pfad vollständig bei, einschließlich eines etwaigen Pfadpräfixes.

<figure><img src="../../../../../../.gitbook/assets/settings-sso-settings-20261208-de.png" alt="Integration und SSO mit den SSO-Dienstanbieter-Einstellungen für Entitäts-ID, SLO URL, SSO URL und den Download von Zertifikat und Metadaten"><figcaption><p>Unter SSO-Dienstanbieter-Einstellungen finden Sie die Daten und Metadaten für die Konfiguration in Microsoft Entra.</p></figcaption></figure>

## 2. Die Microsoft-Entra-Anwendung erstellen

Erstellen Sie im [Microsoft Entra Admin Center](https://entra.microsoft.com/) eine **Unternehmensanwendung** über **Neue Anwendung → Eigene Anwendung erstellen** und die Option für Anwendungen außerhalb des Katalogs. Öffnen Sie **Einmaliges Anmelden → SAML**. Verwenden Sie in der **Grundlegenden SAML-Konfiguration** die Entitäts-ID aus den DocBits-Metadaten (`EntityDescriptor` → `entityID`) als Microsoft-**Bezeichner (Entitäts-ID)**. Verwenden Sie die ACS-Adresse (`AssertionConsumerService` → `Location`) als **Antwort-URL (ACS-URL)**. Setzen Sie die Abmelde-URL aus `SingleLogoutService` → `Location`, falls Ihre Konfiguration sie erfordert. Klären Sie eine zusätzliche Anmelde-URL und Anforderungen an Claims mit Ihrem Identitätsadministrator.

Weisen Sie unter **Benutzer und Gruppen** einen Testbenutzer oder eine Testgruppe zu. Die [aktuelle Microsoft-Anleitung zur SAML-Einrichtung und Benutzerzuweisung](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso) zeigt die Schritte im Entra-Portal und erklärt diese Felder. Die Screenshots des Entra-Portals pflegt Microsoft.

## 3. Microsoft-Metadaten in DocBits importieren

Laden Sie in der SAML-Einrichtung der Entra-Anwendung die **Verbundmetadaten-XML (Federation Metadata XML)** herunter. Microsoft dokumentiert diese Datei in seiner [Anleitung zu Verbundmetadaten](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso-rpsts#download-metadata-and-certificates-from-microsoft-entra). Kehren Sie in DocBits zu **Einstellungen → System & Administration → Integration und SSO → Einstellungen des Identitätsdienstanbieters** zurück. Tragen Sie die Microsoft-**Mandanten-ID** ein. Wählen Sie in der Zeile **Datei hochladen** mit **Import** die Federation-Metadata-XML-Datei aus und wählen Sie dann **Konfigurieren Sie**, um sie hochzuladen und zu speichern. Wählen Sie die XML-Datei aus, bevor Sie **Konfigurieren Sie** wählen; eine Mandanten-ID allein genügt nicht. Halten Sie beim Testen von SSO eine funktionierende Administrator-Anmeldung bereit.

## 4. Die Anmeldung testen

Bitten Sie den zugewiesenen Testbenutzer, eine neue Browsersitzung zu starten und sich über das konfigurierte Microsoft-Konto anzumelden. Prüfen Sie, ob der Benutzer in der vorgesehenen DocBits-Organisation landet und den erwarteten Zugriff hat. Schlägt die Anmeldung fehl, vergleichen Sie Entitäts-ID, ACS-URL, Mandant, Zuweisungen, Claims und Metadaten in beiden Systemen, bevor Sie die Konfiguration ändern.

**Passende Anleitungen** · [Single Sign-On (SSO) konfigurieren](../README.md) · [Verbinden Sie DocBits mit Infor SSO](../../../../../../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md)
