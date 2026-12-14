# Websuche aktivieren und steuern

> Unter Einstellungen, Organisation, Funktionen sehen Sie den Status. An bedeutet, dass die Organisation die Funktion erlaubt. Bei Aus prüfen Sie die Voraussetzungen. Noch nicht verfügbar bedeutet, dass Sie die Funktion hier derzeit nicht einschalten können. In unserer Testumgebung waren eigene Modelle und MCP-Dienste aktiviert. Websuche, externe Datenquellen, Code-Umgebung und Kanäle waren noch nicht verfügbar. Die Anzeige eines Schalters allein belegt keine nutzbare Verbindung. [Administration](administration.md)

Mit der Websuche kann Company Brain **öffentliche Informationen im Internet** nachschlagen. Sie schalten sie als Administrator **pro Organisation** ein. Sie ist **standardmäßig aus**. Ihre Benutzer finden, wie sie fragen und Treffer lesen, unter [Websuche im Assistenten nutzen](web-search-use.md).

{% hint style="warning" %}
Die Websuche ist eine Funktion nach dem Prinzip **Best Effort**. Treffer sind Links mit einem kurzen Textauszug aus öffentlichen Webseiten. Sie sind nicht geprüft und ersetzen keine Abfrage in einem amtlichen Register.
{% endhint %}

{% hint style="info" %}
Das hier beschriebene Verhalten haben wir am 28. November 2026 auf unserer DocBits-Local-Testinstallation gemessen. Wie zuverlässig die Websuche in Ihrer Umgebung arbeitet, sagt diese Seite nicht.
{% endhint %}

## Websuche einschalten

1. Öffnen Sie **Company Brain** → **Einstellungen** und wählen Sie den Reiter **Organisation**. Nur Administratoren sehen diesen Reiter.
2. Scrollen Sie zu **Funktionen**.
3. Schalten Sie **Websuche** ein.

Die Einstellung gilt für die ganze Organisation. Ist die Websuche aus, weist der Assistent den Benutzer darauf hin, dass ein Administrator sie unter **Funktionen** einschalten kann.

Der Hinweis auf dem Bildschirm lautet: „Der Assistent darf im Internet suchen. Die Suchanfragen verlassen DocBits.“ Schalten Sie die Websuche nur ein, wenn Ihr Unternehmen das erlaubt.

## Suche ohne Rückfrage

Unter **Funktionen** gibt es einen zweiten Schalter, **Websuche ohne Rückfrage**. Er setzt voraus, dass die Websuche an ist, und ist standardmäßig aus.

* **Aus (Standard):** Vor jeder Suche zeigt der Assistent dem Benutzer den Suchtext und fragt nach Bestätigung (**Senden** oder **Nicht senden**). Ohne Bestätigung verlässt nichts DocBits.
* **An:** Ein Suchtext, der aus der Frage des Benutzers stammt, wird ohne Rückfrage gesendet. Suchtexte, die der Assistent selbst formuliert hat, werden laut Hinweis auf dem Bildschirm weiterhin immer bestätigt.

## Datenschutz

* **Keine langen Zahlen im Suchtext.** Der Assistent darf keine längeren Zahlenfolgen, etwa Rechnungs-, Konto- oder IBAN-Nummern, in einen Suchtext schreiben. Der Suchtext wird vor dem Senden geprüft. Enthält er Zeichen oder Zahlen, die aus Datenschutzgründen nicht gesendet werden, wird die Suche nicht gesendet und der Benutzer sieht eine Meldung.
* **Suchtexte werden nicht protokolliert.**
* **Treffer sind ungeprüfte Webinhalte** mit Quellenangabe. Der Assistent nennt die Quelle; ob der Benutzer ihr vertraut, entscheidet er selbst.

## Anbieter und Best Effort

Standardmäßig läuft die Websuche **über DocBits**. Sie brauchen weder einen Schlüssel noch ein Konto bei einem Suchanbieter.

* Die Suche läuft **ohne Schlüssel** über DocBits. Sie ist als **Best Effort** gekennzeichnet: Bei automatisierten Abfragen kann sie gesperrt oder ungenau sein, dann liefert eine Suche kein oder ein schlechtes Ergebnis.
* Ein Treffer besteht aus einem **Link und einem kurzen Textauszug**, nicht aus dem Text der Seite.
* Den Anbieter können Sie auf dem Bildschirm nicht ändern. Ein eigener Suchanbieter mit eigenem Schlüssel ist **geplant**, aber in der Oberfläche **noch nicht verfügbar**.

## Limits

* **Höchstens 3 Suchen pro Frage.** Abgelehnte Suchen (**Nicht senden**) zählen nicht mit, bis zu 10 Ablehnungen.
* Die Websuche läuft im Modus Smart Reasoning und ist im Modus Quick Answer aus. Siehe [Den richtigen Agenten wählen](choose-the-right-agent.md).
* Die Websuche ist **keine Registerabfrage** und gibt **keine Rechtsberatung**.

## Meldungen, die Ihre Benutzer sehen können

| Meldung | Bedeutung | Was Sie tun können |
| --- | --- | --- |
| Die Websuche ist für Ihre Organisation nicht eingeschaltet. Ein Administrator kann sie unter Funktionen einschalten. | Der Schalter ist aus. | Schalten Sie **Websuche** unter **Funktionen** ein, wenn Ihr Unternehmen das erlaubt. |
| Die Suchanfrage enthält Zeichen oder Zahlen, die aus Datenschutzgründen nicht gesendet werden. | Der Suchtext enthielt eine lange Zahlenfolge oder andere Zeichen. | Der Benutzer sollte ohne die Zahl fragen. |
| Die Websuche wurde nicht gesendet, weil sie nicht bestätigt wurde. | Der Benutzer hat **Nicht senden** gewählt oder nicht bestätigt. | Nichts; der Benutzer fragt erneut. |
| Die Websuche ist gerade nicht verfügbar. / Die Websuche hat kein Ergebnis geliefert. Bitte versuchen Sie es später erneut. | Der Suchdienst hat nicht geantwortet oder nichts geliefert. Das kann bei einer Best-Effort-Suche vorkommen. | Der Benutzer versucht es später erneut. |
| Zu viele Websuchen in kurzer Zeit. | Die Zahl der Suchen ist begrenzt. | Der Benutzer wartet einen Moment. |
| Die Websuche ist für dieses Konto nicht erlaubt. | Das Konto darf sie nicht nutzen. | Prüfen Sie, ob dieses Konto die Websuche nutzen darf. |

Siehe auch: [Websuche im Assistenten nutzen](web-search-use.md), [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md) und [Was Company Brain kann und was nicht](what-it-can-and-cannot-do.md).
