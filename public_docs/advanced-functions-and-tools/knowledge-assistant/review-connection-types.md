# Verbindungsarten prüfen

Wenn der Wissensassistent Ihre Dokumente liest, kann er einen **Wissensgraphen** aufbauen: die Dinge, die er findet (Firmen, Rechnungen, Bestellungen, Verträge), und die **Verbindungen** zwischen ihnen, zum Beispiel „Lieferant stellt Rechnung aus“. Die Art einer Verbindung, hier „stellt aus“, heißt **Verbindungsart**.

Ist **Neue Verbindungsarten automatisch finden** eingeschaltet, schlägt der Assistent auch Verbindungsarten vor, die vorher niemand aufgelistet hat. Ein Vorschlag ändert nichts, bis Sie entscheiden: Seine Verbindungen bleiben **ausgeblendet** und werden in Suche und Chat nicht verwendet. Sie geben jede Art frei, ändern sie oder lehnen sie ab, und Sie können Ihre Entscheidungen zurücknehmen.

{% hint style="info" %}
Alle Beispiele auf dieser Seite verwenden **erfundene Demo-Daten**: fiktive Firmen, Belegnummern und Bestellungen. Es sind keine Kundendaten.
{% endhint %}

## Einschalten

1. Öffnen Sie die Wissensdatenbank und wählen Sie ihre **Einstellungen** (Zahnrad neben den Reitern **Dokumente** und **Graph**).
2. Öffnen Sie **Wissensgraph** und schalten Sie **Neue Verbindungsarten automatisch finden** ein.

Die Einstellung gilt für Dokumente, die **ab jetzt** gelesen werden. Ist sie aus, werden Verbindungen wie bisher ohne Prüfung übernommen. Bereits vorhandene Verbindungen ändert das Einschalten nicht.

## Die Prüfung öffnen

Sie brauchen das Recht, die Wissensdatenbank zu **bearbeiten**. Öffnen Sie den Reiter **Graph**. Neben der Zeile „Alle … Entitäten“ steht eine Schaltfläche **N Vorschläge prüfen**. Ist nichts offen, heißt sie **Verbindungsarten verwalten**, damit Sie freigegebene und abgelehnte Arten trotzdem ansehen können.

<figure><img src="../../.gitbook/assets/ka-ontology-review-list-en.png" alt="Reiter Graph einer Wissensdatenbank mit dem Bereich Review connection types rechts: Reiter To review, Approved und Rejected und eine Liste vorgeschlagener Verbindungsarten mit Anzahl der Verbindungen und je einem Beispiel"><figcaption><p>Der Bereich zum Prüfen der Verbindungsarten neben dem Graphen. Jede Art zeigt, wie viele Verbindungen sie hat, und ein Beispiel. Die Abbildung zeigt die englische Oberfläche; in der deutschen heißen die Reiter „Zu prüfen“, „Freigegeben“ und „Abgelehnt“.</p></figcaption></figure>

## Drei Listen

| Liste | Was darin steht | Was das für Suche und Chat bedeutet |
| --- | --- | --- |
| **Zu prüfen** | Arten, die der Assistent gefunden hat und über die noch niemand entschieden hat | Ihre Verbindungen bleiben ausgeblendet, bis Sie entscheiden |
| **Freigegeben** | Arten, die Sie freigegeben haben, und die Arten, die schon in den Einstellungen der Wissensdatenbank stehen | Überall sichtbar |
| **Abgelehnt** | Arten, die Sie abgelehnt haben | Ausgeblendet. Sie werden nicht erneut vorgeschlagen, bis Sie sie wiederherstellen |

Jeder Reiter zeigt seine Anzahl. Bei vielen Arten erscheint ein Suchfeld. Jede Liste zeigt höchstens die 100 häufigsten Arten.

## Über eine vorgeschlagene Art entscheiden

Klicken Sie unter **Zu prüfen** auf eine Art. Sie sehen Beispielverbindungen, jeweils mit der Stelle im Dokument, an der sie gefunden wurden, und dem Dokumentnamen. Wählen Sie eine von drei Schaltflächen:

* **Freigeben.** Die Art kommt zu den freigegebenen. Ihre Verbindungen werden in Suche und Chat sichtbar.
* **Ändern …** Öffnet ein kleines Formular mit zwei Wegen:
  * **Anders benennen.** Gibt die Art unter einem Namen Ihrer Wahl frei. Künftige Funde mit dem alten Namen landen automatisch unter dem neuen.
  * **Ist dasselbe wie …** Sagt, dass die Art eine bereits vorhandene freigegebene Art meint (der Assistent wählt eine ähnliche vor, wenn er eine findet). Die Verbindungen wandern zu dieser Art, und künftige Funde landen dort.
* **Ablehnen.** Die Verbindungen bleiben ausgeblendet, und die Art wird nicht erneut vorgeschlagen.

Nach einer Entscheidung springt die Prüfung zur nächsten Art, sodass Sie die Liste Klick für Klick abarbeiten können.

Sind viele Arten offen, gibt **Alle mehrfach gefundenen freigeben** jede Art mit mindestens zwei Verbindungen in einem Schritt frei. Die Schaltfläche nennt vor dem Klick, wie viele Arten sie umfasst.

## Rückgängig machen

Nach einer Entscheidung nennt eine grüne Zeile, was passiert ist, und bietet **Rückgängig** an. Sie können Ihre Meinung auch später über eine andere Liste ändern:

* Unter **Freigegeben** wählen Sie **Ändern …**, um eine Art umzubenennen oder mit einer anderen freigegebenen Art zusammenzuführen, oder **Freigabe zurücknehmen**. Die Art geht zurück zu **Zu prüfen**, und ihre Verbindungen sind wieder ausgeblendet.
* Unter **Abgelehnt** wählen Sie **Wiederherstellen**. Die Art geht zurück zu **Zu prüfen**.

<figure><img src="../../.gitbook/assets/ka-ontology-approve-undo-en.png" alt="Bereich zum Prüfen der Verbindungsarten mit der Meldung, dass eine Art freigegeben wurde und jetzt in Suche und Chat sichtbar ist, mit dem Link Undo"><figcaption><p>Nach einer Entscheidung nennt der Bereich, was sich geändert hat, und bietet Rückgängig an. Die Abbildung zeigt die englische Oberfläche („Undo“).</p></figcaption></figure>

{% hint style="warning" %}
**Ein Zusammenführen lässt sich nicht mit einem Klick zurücknehmen.** Nach **Ist dasselbe wie …** sind die Verbindungen in die andere Art verschoben. Wenn Sie unsicher sind, nutzen Sie **Anders benennen** oder **Ablehnen**; beides lässt sich zurücknehmen.
{% endhint %}

## Endgültig löschen

Eine abgelehnte Art behält ihre ausgeblendeten Verbindungen, damit Sie sie wiederherstellen können. **Endgültig löschen** unter **Abgelehnt** entfernt diese Verbindungen für immer, nach einer Rückfrage, die nennt, wie viele Verbindungen gelöscht werden. Die Art bleibt abgelehnt, bis Sie sie wiederherstellen. Das ist der einzige Schritt, der sich nicht zurücknehmen lässt.

<figure><img src="../../.gitbook/assets/ka-ontology-rejected-en.png" alt="Der Reiter Rejected mit einer abgelehnten Art, ihrer Beispielverbindung und den Schaltflächen Restore und Delete for good"><figcaption><p>Eine abgelehnte Art mit Wiederherstellen und Endgültig löschen. Die Abbildung zeigt die englische Oberfläche („Restore“, „Delete for good“).</p></figcaption></figure>

## Was „ausgeblendet“ bedeutet

Ausgeblendete Verbindungen werden bei der Suche im Wissensgraphen nicht verwendet und kommen in den Antworten auf Ihre Fragen nicht vor. Im Graphbild sind die Verbindungen der Art, die Sie gerade ansehen, als **gestrichelte Linien** eingezeichnet, damit Sie sehen, wo sie verlaufen. Ausgeblendete Verbindungen bleiben erhalten; sie werden nur weggelassen, bis Sie die Art freigeben.

## Typische Fragen

| Frage | Antwort |
| --- | --- |
| Ich habe es eingeschaltet, sehe aber keine Vorschläge. | Die Einstellung gilt für Dokumente, die ab jetzt gelesen werden. Laden Sie neue Dokumente hoch oder verarbeiten Sie vorhandene erneut. Vorschläge erscheinen, wenn der Assistent eine Verbindungsart findet, die noch nicht in Ihrer Liste steht. |
| Zwei Arten bedeuten dasselbe („stellt aus“ und „hat ausgestellt“). | Öffnen Sie eine, wählen Sie **Ändern …** und dann **Ist dasselbe wie …**. |
| Ich habe eine Art versehentlich freigegeben. | Wählen Sie **Rückgängig** in der grünen Zeile oder **Freigabe zurücknehmen** unter **Freigegeben**. |
| Sieht jemand ohne Bearbeitungsrecht die Prüfung? | Nein. Die Prüfung ist für Personen, die die Wissensdatenbank bearbeiten dürfen. |
| Was passiert mit einer abgelehnten Art, wenn neue Dokumente kommen? | Neue Verbindungen dieser Art werden nicht gespeichert, und die Art wird nicht erneut vorgeschlagen, bis Sie sie wiederherstellen. |

Siehe auch [Festlegen, woher eine Verbindung kommt](set-connection-source.md), um eine Verbindungsart nur aus bestimmten Quellen zuzulassen, und [Modelle, Grenzen und Glossar](models-limits-glossary.md).
