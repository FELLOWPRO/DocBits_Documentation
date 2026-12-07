# Anmeldungen (Activity & Audit)

Der Reiter **Sign-ins** zeigt Administratoren, wann sich Personen bei DocBits angemeldet haben, wie sie sich angemeldet haben und welche Versuche fehlgeschlagen sind. Er ersetzt die frühere Seite „Anmelde-Analyse“; die alte Adresse `/settings/login-analytics` öffnet diesen Reiter.

> **Zugriff:** Öffnen Sie mit einem Administratorkonto **Einstellungen → System & Administration → Activity & Audit** und wählen Sie den Reiter **Sign-ins**. Für die letzte Anmeldung eines einzelnen Benutzers genügt die Seite [Benutzer](README.md).

## Anmeldungen finden

| Bedienelement | Was es bewirkt |
|---|---|
| **Search** | Findet Anmeldungen einer Person. Geben Sie mindestens zwei Zeichen ein. |
| **Period** | Beschränkt die Liste auf die letzten 7, 30 oder 90 Tage (Standard: 30). Längere Zeiträume werden nur angeboten, wenn die Umgebung so viel Verlauf aufbewahrt. |
| **Result** | Zeigt nur **Successful** oder nur **Failed** Anmeldungen; ohne Auswahl werden beide angezeigt. |
| **Refresh** | Lädt die Liste neu. |

## Diagramm und Zusammenfassung

Über der Tabelle zeigt ein Diagramm erfolgreiche und fehlgeschlagene Anmeldungen über den gewählten Zeitraum, dazu ein Satz, der den Zeitraum zusammenfasst (Anzahl der Anmeldungen und der unterschiedlichen Personen). Gibt es fehlgeschlagene Versuche, verlinkt der Satz darauf, sodass Sie die Liste mit einem Klick filtern können.

## Tabelle

| Spalte | Bedeutung |
|---|---|
| **User** | Die Person, die sich angemeldet hat. |
| **When** | Datum und Uhrzeit des Versuchs. |
| **Method** | Wie sich die Person angemeldet hat: Passwort, SAML, Microsoft, Google oder andere. |
| **Result** | **Successful** oder **Failed**. Mehrere fehlgeschlagene Versuche in Folge werden als ein Eintrag mit ihrer Anzahl angezeigt. |
| **Reason** | Bei fehlgeschlagenen Versuchen der Grund, zum Beispiel ein falsches Passwort. |
| **Browser · Device** | Der Browser und die Art des Geräts (Desktop, Tablet oder Mobilgerät). |

User, When, Method und Result lassen sich per Klick auf die Überschrift sortieren. Die Tabelle zeigt 10, 25 oder 50 Einträge pro Seite.

Konten und ihre Rechte ändern Sie auf der Seite [Benutzer](README.md). Wer Ressourcen erstellt, geändert oder gelöscht hat, finden Sie im [Access Audit](../../../log-settings/access-audit.md).
