# Integration und SSO

Auf der Seite **Integration und SSO** lassen Administratoren andere Systeme und Identitätsanbieter mit DocBits verbinden: **API-Schlüssel** geben Skripten, Ihrem ERP oder Partneranwendungen Zugriff, ohne dass sich ein Benutzer anmeldet, und **Single Sign-On (SSO)** lässt Ihre Benutzer sich mit dem Firmenlogin anmelden. Sie öffnen sie unter **Einstellungen → System & Administration → Integration und SSO**.

<figure><img src="../../../../.gitbook/assets/integration_sso-de.png" alt="Seite Integration und SSO mit den Abschnitten API-Schlüssel, ID, SSO-Dienstanbieter-Einstellungen und Einstellungen des Identitätsdienstanbieters"><figcaption><p>SSO-Einstellungen in der deutschen Oberfläche. Organisationskennungen und Eingabewerte sind ausgeblendet.</p></figcaption></figure>

| Abschnitt auf der Seite | Wofür er dient | Details |
|---|---|---|
| **API-Schlüssel** | Die Schlüssel erstellen, benennen, bearbeiten, widerrufen und löschen, mit denen andere Systeme die DocBits-API aufrufen | [API-Schlüssel verwalten](api-key-management.md), [API-Aufrufe und Beispiele](api-calls-and-examples.md) |
| **ID** | Zeigt Ihre **Org-ID** und die **Unterorganisations-ID** der Unterorganisation, in der Sie arbeiten. Sie benötigen sie, wenn Sie den Support kontaktieren oder wenn eine Integration nach Ihrer Organisation fragt | siehe unten |
| **SSO-Dienstanbieter-Einstellungen** | Die DocBits-Werte (Entitäts-ID, SSO URL, SLO URL, Zertifikat, Metadaten), die Sie Ihrem Identitätsanbieter geben. Für Administratoren sichtbar | [Single Sign-On (SSO) konfigurieren](configuring-single-sign-on-sso/README.md) |
| **Einstellungen des Identitätsdienstanbieters** | Hier tragen Sie die Mandanten-ID ein und laden die Metadaten-XML Ihres Identitätsanbieters hoch. Für Administratoren sichtbar | [Konfiguration des Identitätsdienstanbieters](identity-service-provider-configuration.md) |

## ID

| Feld | Beschreibung |
|-------|-------------|
| **Org-ID** | Die eindeutige Kennung Ihrer Organisation. |
| **Unterorganisations-ID** | Die ID der aktuell ausgewählten Unterorganisation. Sie ändert sich, wenn Sie die Unterorganisation wechseln. |

## Eine Integration planen

Bevor Sie eine Integration konfigurieren, legen Sie fest, welche Systeme Daten austauschen sollen und welche Abläufe Sie automatisieren möchten. Verwenden Sie einen API-Schlüssel pro System, damit Sie einen abschalten können, ohne die anderen zu stören. Siehe [Häufige Probleme beheben](troubleshooting-common-issues.md).
