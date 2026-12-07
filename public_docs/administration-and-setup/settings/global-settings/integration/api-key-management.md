---
description: >-
  Wie Sie die API Keys finden und erstellen, mit denen andere Systeme Zugriff auf
  DocBits erhalten
---

# API-Schlüssel verwalten

Ein API Key erlaubt es einem anderen System — Ihrem ERP, einem Skript oder einer Partneranwendung — mit DocBits zu sprechen, ohne dass sich ein Benutzer anmeldet. Ihre Organisation kann so viele Keys halten, wie Sie benötigen, und jeder wird für sich verwaltet: Geben Sie ihm einen eigenen Namen, entscheiden Sie, ob er abläuft, und widerrufen Sie ihn einzeln, falls er jemals offengelegt wird.

Weil jede Integration ihren eigenen Key haben kann, können Sie einen abschalten, ohne einen der anderen zu stören.

## Die API-Key-Verwaltung öffnen

Gehen Sie zu **Einstellungen → System & Administration → Integration und SSO**.

<figure><img src="../../../../.gitbook/assets/api-key-settings-overview-de.png" alt="Deutscher Abschnitt API-Schlüssel mit Schaltfläche API-Schlüssel erstellen"><figcaption><p>Deutscher Abschnitt API-Schlüssel mit Schaltfläche API-Schlüssel erstellen</p></figcaption></figure>

Der Abschnitt **API-Schlüssel** oben auf der Seite listet jeden Key auf, den Ihre Organisation besitzt.

<figure><img src="../../../../.gitbook/assets/api-key-list-de.png" alt="Deutsche API-Schlüsselliste; Schlüsselwerte und Organisationsdaten sind ausgeblendet"><figcaption><p>Deutsche API-Schlüsselliste; Schlüsselwerte und Organisationsdaten sind ausgeblendet</p></figcaption></figure>

## Die Liste verstehen

<figure><img src="../../../../.gitbook/assets/s150-api-key-list-row-de.png" alt="API-Schlüsselliste mit ausgeblendeten Schlüsseln und Kontodaten."><figcaption><p>API-Schlüsselliste mit ausgeblendeten Schlüsseln und Kontodaten.</p></figcaption></figure>

| Spalte | Was sie Ihnen sagt |
| --- | --- |
| **Schlüssel** | Die ersten Zeichen des Keys, gefolgt von `****`. Das Kopiersymbol daneben kopiert dieses sichtbare Präfix, nicht den vollständigen Key. Der Rest wird nach dem Erstellen nie wieder angezeigt — siehe [Einen API Key erstellen](#einen-api-key-erstellen). |
| **Name** | Der Name, den Sie dem Key gegeben haben, mit seiner Beschreibung darunter. |
| **Läuft ab** | Das Datum, an dem der Key aufhört zu funktionieren, oder **Nie**, wenn Sie keines gesetzt haben. |
| **Zuletzt verwendet** | Wann zuletzt eine Anfrage mit diesem Key eingegangen ist. **Nie verwendet** bedeutet, dass ihn noch kein System verwendet hat — nützlich, um Keys zu erkennen, die Sie gefahrlos entfernen können. |
| **Status** | **aktiv** bedeutet, dass der Key funktioniert. Ein widerrufener Key ist dauerhaft abgeschaltet. |
| **Aktionen** | Das Drei-Punkte-Menü: **Bearbeiten** ändert Name und Beschreibung, **Widerrufen** schaltet den Key dauerhaft ab, und **Löschen** entfernt einen bereits widerrufenen Key. |

Wenn Sie mehr Keys haben, als auf eine Seite passen, verwenden Sie die Blätterelemente unten in der Liste.

{% hint style="info" %}
**Zuletzt verwendet** ist der schnellste Weg, Keys zu finden, die niemand mehr braucht. Ein Key, der nie verwendet wurde oder seit Monaten nicht mehr, ist ein guter Kandidat zum Widerrufen.
{% endhint %}

## Einen API Key erstellen

1. Klicken Sie oben rechts im Abschnitt API-Schlüssel auf **+ API-Schlüssel erstellen**.
2. Füllen Sie den Dialog aus:

<figure><img src="../../../../.gitbook/assets/api-key-create-dialog-de.png" alt="Deutscher Dialog API-Schlüssel erstellen mit Schlüsselname, Beschreibung und Ablauf"><figcaption><p>Deutscher Dialog API-Schlüssel erstellen mit Schlüsselname, Beschreibung und Ablauf</p></figcaption></figure>

| Feld | Was Sie eintragen |
| --- | --- |
| **Schlüsselname** | Erforderlich. Benennen Sie ihn nach dem System, das ihn verwenden wird — `M3 Production`, `Invoice Import Script` — damit Sie später erkennen, zu welcher Integration ein Key gehört. |
| **Beschreibung** | Optional. Platz für eine Notiz, wofür der Key da ist oder wer ihn eingerichtet hat. |
| **Ablauf** | Wählen Sie ein Ablaufdatum oder belassen Sie es auf **Läuft nie ab**. Ein Ablaufdatum ist die sicherere Wahl: Der Key verabschiedet sich von selbst, falls die Integration einmal vergessen wird. |

3. Klicken Sie auf **Erstellen**. DocBits zeigt Ihnen den neuen Key einmalig in einem Dialog mit einem Kopiersymbol.
4. Kopieren Sie den Key über das Kopiersymbol und fügen Sie ihn direkt in das System ein, das ihn verwenden wird, oder in Ihren Passwortmanager.
5. Aktivieren Sie **Ich habe diesen Schlüssel kopiert und gespeichert** und klicken Sie auf **Fertig**.

{% hint style="danger" %}
**Der vollständige Key wird nur ein einziges Mal angezeigt.** DocBits speichert einen Einweg-Hash des Schlüssels und ein kurzes Präfix zur Identifizierung. Weder Ihre Administratoren noch der DocBits-Support können den ursprünglichen vollständigen Schlüssel aus diesem Hash abrufen. Wenn Sie ihn verlieren, widerrufen Sie ihn und erstellen Sie einen neuen.
{% endhint %}

Behandeln Sie den Key wie ein Passwort. Wer ihn hat, kann mit den Dokumenten und Daten Ihrer Organisation arbeiten.

Informationen zu Passwort-Hashing, TLS, Sichtbarkeit für Anbieter und zum Unterschied zwischen DocBits-Keys und Zugangsdaten für angebundene Systeme finden Sie unter [Sichere Speicherung von Zugangsdaten](../../../../security/secure-storage-of-credentials.md).

## Einen Key widerrufen oder löschen

* **Widerrufen** Sie einen Key, sobald er offengelegt wurde oder die Integration eingestellt wird. DocBits bittet um Bestätigung und warnt, dass *diese Aktion nicht rückgängig gemacht werden kann*; der Key funktioniert sofort nicht mehr.
* **Löschen** ist nur für Keys möglich, die bereits widerrufen wurden. Es entfernt den Key dauerhaft aus der Liste und lässt sich nicht rückgängig machen.
* Erstellen Sie nach dem Widerrufen eines Keys einen neuen und aktualisieren Sie die Integration, die ihn verwendet hat. Verwenden Sie einen Key pro System und ersetzen Sie Keys regelmäßig, indem Sie zuerst den neuen Key erstellen und danach den alten widerrufen.
