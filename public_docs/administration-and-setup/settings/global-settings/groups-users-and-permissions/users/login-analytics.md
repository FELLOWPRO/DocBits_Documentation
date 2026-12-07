# Anmeldungen (Aktivität & Audit)

Der Reiter **Anmeldungen** zeigt Administratoren, wann sich Personen bei DocBits angemeldet haben, wie sie sich angemeldet haben und welche Versuche fehlgeschlagen sind. Er ersetzt die frühere Seite „Anmelde-Analyse“; die alte Adresse `/settings/login-analytics` öffnet diesen Reiter.

> **Zugriff:** Öffnen Sie mit einem Administratorkonto **Einstellungen → System & Administration → Aktivität & Audit** und wählen Sie den Reiter **Anmeldungen**. Für die letzte Anmeldung eines einzelnen Benutzers genügt die Seite [Benutzer](README.md).

<figure><img src="../../../../../.gitbook/assets/users-signins-20261207-de.png" alt="Seite Aktivität &#x26; Audit mit geöffnetem Reiter Anmeldungen, dem Diagramm Anmeldungen pro Tag und der Tabelle der Anmeldungen; die Benutzernamen sind Platzhalter"><figcaption><p>Der Reiter Anmeldungen mit Diagramm und Tabelle. Die Benutzernamen sind Platzhalter.</p></figcaption></figure>

## Anmeldungen finden

| Bedienelement | Was es bewirkt |
|---|---|
| **Benutzer suchen** | Findet Anmeldungen einer Person. Geben Sie mindestens zwei Zeichen ein. |
| **7T / 30T / 90T** | Beschränkt die Liste auf die letzten 7, 30 oder 90 Tage (Standard: 30). Längere Zeiträume werden nur angeboten, wenn die Umgebung so viel Verlauf aufbewahrt. |
| **Ergebnis** | Zeigt nur **Erfolgreich** oder nur **Fehlgeschlagen** Anmeldungen; ohne Auswahl werden beide angezeigt. |
| **Aktualisieren** | Lädt die Liste neu. |

## Diagramm und Zusammenfassung

Über der Tabelle zeigt ein Diagramm erfolgreiche und fehlgeschlagene Anmeldungen über den gewählten Zeitraum, dazu ein Satz, der den Zeitraum zusammenfasst (Anzahl der Anmeldungen und der unterschiedlichen Personen). Gibt es fehlgeschlagene Versuche, verlinkt der Satz darauf, sodass Sie die Liste mit einem Klick filtern können.

## Tabelle

| Spalte | Bedeutung |
|---|---|
| **Benutzer** | Die Person, die sich angemeldet hat. |
| **Wenn** | Datum und Uhrzeit des Versuchs. |
| **Methode** | Wie sich die Person angemeldet hat: Passwort, SAML, Microsoft, Google oder andere. |
| **Ergebnis** | **Erfolgreich** oder **Fehlgeschlagen**. Mehrere fehlgeschlagene Versuche in Folge werden als ein Eintrag mit ihrer Anzahl angezeigt. |
| **Grund** | Bei fehlgeschlagenen Versuchen der Grund, zum Beispiel ein falsches Passwort. |
| **Browser · Gerät** | Der Browser und die Art des Geräts (Desktop, Tablet oder Mobilgerät). |

Benutzer, Wenn, Methode und Ergebnis lassen sich per Klick auf die Überschrift sortieren. Die Tabelle zeigt 10, 25 oder 50 Einträge pro Seite.

Konten und ihre Rechte ändern Sie auf der Seite [Benutzer](README.md). Wer Ressourcen erstellt, geändert oder gelöscht hat, finden Sie im [Access Audit](../../../log-settings/access-audit.md).
