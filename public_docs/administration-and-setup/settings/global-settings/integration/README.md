# Integration und SSO

Die Seite **Integration & SSO** ist der Ort, an dem Administratoren andere Systeme und Identitätsanbieter mit DocBits verbinden: **API keys** geben Skripten, Ihrem ERP oder Partneranwendungen Zugriff, ohne dass sich ein Benutzer anmeldet, und **single sign-on (SSO)** lässt Ihre Benutzer sich mit dem Firmenlogin anmelden. Sie öffnen sie unter **Settings → System & Administration → Integration & SSO**.

<figure><img src="../../../../.gitbook/assets/prior-t010-en.png" alt="Integration and SSO page with the sections API Key, ID, SSO Service Provider Settings and Identity Service Provider Settings"><figcaption><p>Die Seite Integration & SSO.</p></figcaption></figure>

| Abschnitt auf der Seite | Wofür er dient | Details |
|---|---|---|
| **API Key** | Die Schlüssel erstellen, benennen, bearbeiten, widerrufen und löschen, mit denen andere Systeme die DocBits API aufrufen | [API keys verwalten](api-key-management.md), [API-Aufrufe und Beispiele](api-calls-and-examples.md) |
| **ID** | Zeigt Ihre **Org ID** und die **Sub Org ID** der Unterorganisation, in der Sie gerade arbeiten. Sie benötigen sie, wenn Sie den Support kontaktieren oder wenn eine Integration nach Ihrer Organisation fragt | unten |
| **SSO Service Provider Settings** | Die DocBits-Werte (Entity ID, SSO Url, SLO Url, Zertifikat, Metadaten), die Sie Ihrem Identitätsanbieter geben. Für Administratoren sichtbar | [Single Sign-On (SSO) konfigurieren](configuring-single-sign-on-sso/README.md) |
| **Identity Service Provider Settings** | Hier geben Sie die Tenant ID ein und laden die Metadaten-XML Ihres Identitätsanbieters hoch. Für Administratoren sichtbar | [Identity Service Provider konfigurieren](identity-service-provider-configuration.md) |

## ID

| Feld | Beschreibung |
|-------|-------------|
| **Org ID** | Die eindeutige Kennung Ihrer Organisation. |
| **Sub Org ID** | Die ID der aktuell ausgewählten Unterorganisation. Sie ändert sich, wenn Sie die Unterorganisation wechseln. |

## Eine Integration planen

Bevor Sie eine Integration konfigurieren, legen Sie fest, welche Systeme Daten austauschen müssen und welche Workflows Sie automatisieren möchten. Verwenden Sie einen API key pro System, damit Sie einen abschalten können, ohne die anderen zu stören. Siehe [API keys verwalten](api-key-management.md) und [Häufige Probleme beheben](troubleshooting-common-issues.md).
