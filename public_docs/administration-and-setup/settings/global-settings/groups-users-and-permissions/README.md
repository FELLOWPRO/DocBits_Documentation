# Gruppen, Benutzer und Berechtigungen

Diese drei Bereiche beantworten drei verschiedene Fragen: **wer** sich anmelden kann (Benutzer), **in welcher Unternehmenseinheit** er arbeitet (Unter-Organisationen) und **was** er tun und sehen darf (Gruppen und Berechtigungen). Alle drei finden Sie unter **Einstellungen → Organisation & Zugriff**.

| Wenn Sie … möchten | Öffnen Sie … |
| --- | --- |
| das Konto einer Person hinzufügen oder bearbeiten, Administratorrechte erteilen oder entziehen | **Einstellungen → Organisation & Zugriff → Benutzer**; lesen Sie [Benutzer](users/README.md). |
| Personen und Dokumente nach Unternehmenseinheit trennen | **Einstellungen → Organisation & Zugriff → Unter-Organisationen**; lesen Sie [Unter-Organisationen](sub-organizations/README.md). |
| steuern, was ein Team je Dokumenttyp und Feld sehen und tun darf | **Einstellungen → Organisation & Zugriff → Gruppen und Berechtigungen**; lesen Sie [Gruppen und Berechtigungen](groups-and-permissions/README.md). |

## Video: Gruppe anlegen und Dokumentzugriff testen

Bei bereits aktivierten Gruppenberechtigungen legt das Video eine eigene Prüfergruppe an und fügt ein Testkonto ohne Administratorrechte hinzu. Die Gruppe darf zugewiesene Rechnungen auflisten, anzeigen und bearbeiten; Löschen, Massenänderungen und Genehmigungen bleiben gesperrt. Nach dem Speichern und erneuten Öffnen der Einstellungen sieht der normale Benutzer die zugewiesene Rechnung und sieht ein nicht zugewiesenes Kontrolldokument nicht.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/de.mp4" %}

[Mit Untertiteln ansehen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/de.html)

## Wenn ein Benutzer ein Dokument oder eine Aktion nicht sehen kann

Prüfen Sie zuerst Konto und Organisation des Benutzers. Prüfen Sie danach die Gruppenberechtigungen des Benutzers: siehe [Zugriffskontrolle](groups-and-permissions/access-control.md) und [Fehlerbehebung](groups-and-permissions/troubleshooting.md). Verwenden Sie ein Testkonto ohne Administratorrechte, um zu bestätigen, welchen Zugriff ein normaler Benutzer tatsächlich hat, bevor Sie eine produktive Organisation ändern, denn Administratoren werden durch Gruppenberechtigungen nie eingeschränkt. Wie Sie das gesamte Berechtigungssystem ein- oder ausschalten, beschreibt [Berechtigungen aktivieren](groups-and-permissions/activating-permissions.md).
