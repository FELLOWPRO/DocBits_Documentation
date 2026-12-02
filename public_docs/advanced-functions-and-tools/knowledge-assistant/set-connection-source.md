# Festlegen, woher eine Verbindung kommt

Ein Wissensgraph kann seine Verbindungen aus verschiedenen Arten von Quellen beziehen. Manchmal soll eine Art die einzige Wahrheit sein. Beispiel: **Bestellungen** sollen nur aus der Bestelltabelle kommen, die Ihr Einkauf exportiert, nicht aus einem Satz in einer E-Mail oder einer Rechnung, die eine Bestellnummer nennt. Das können Sie dem Assistenten sagen, je Verbindungsart oder je Art von Eintrag.

{% hint style="info" %}
Alle Beispiele auf dieser Seite verwenden **erfundene Demo-Daten**. Es sind keine Kundendaten und kein Versprechen für Ergebnisse mit Ihren Dokumenten.
{% endhint %}

## Die vier Quellen

| Quelle | Was es ist |
| --- | --- |
| **Dokumente** | Dateien, die Sie hochgeladen haben: PDF, Word, Text, Markdown, als Text gelesene Fotos |
| **DocBits-Belege** | Dokumente, die aus DocBits in die Wissensdatenbank kopiert wurden (Import oder automatischer Import) |
| **Tabellen** | Excel- und CSV-Dateien (xlsx, xls, csv) |
| **Wiki** | Seiten einer Wiki-Wissensdatenbank |

## Eine Regel für eine Verbindungsart festlegen

1. Öffnen Sie den Reiter **Graph** und dann die Prüfung (**N Vorschläge prüfen** oder **Verbindungsarten verwalten**).
2. Klicken Sie unter **Zu prüfen** oder **Freigegeben** auf eine Verbindungsart.
3. Klicken Sie unter **Woher darf diese Verbindung kommen?** die Quellen an, aus denen diese Art stammen darf. Eine gewählte Quelle ist hervorgehoben.
4. Klicken Sie **Quelle speichern**.

Sind alle vier Quellen gewählt, hat die Art **keine Einschränkung**. Zum Speichern ist mindestens eine Quelle nötig. Eine Zeile unter dem Namen der Art, zum Beispiel **Nur Tabellen**, zeigt, dass eine Regel gesetzt ist. Nach dem Speichern nennt eine grüne Zeile die Art und bietet **Rückgängig** an.

<figure><img src="../../.gitbook/assets/ka-source-badges-en.png" alt="Eine Verbindungsart mit dem Hinweis Only Tables und Beispielverbindungen, jede mit einem Abzeichen Document oder Table und dem Dateinamen"><figcaption><p>Jede Beispielverbindung zeigt, wo sie gefunden wurde: ein Abzeichen für Dokument oder Tabelle und den Dateinamen. Die Art trägt den Hinweis „Nur Tabellen“. Die Abbildung zeigt die englische Oberfläche („Only Tables“, „Document“, „Table“).</p></figcaption></figure>

## Die Regel gilt für neue Verbindungen

{% hint style="warning" %}
Eine Regel gilt für Verbindungen, die **nach** dem Speichern gefunden werden. Bereits vorhandene Verbindungen bleiben, wie sie sind. In der Abbildung ist das erste Beispiel, in einem Dokument gefunden, älter als die Regel. Um eine Regel auf vorhandene Dokumente anzuwenden, verarbeiten Sie diese erneut.
{% endhint %}

Verbindungen aus einer Quelle, die die Regel nicht erlaubt, werden **nicht gespeichert**. Einträge, die nur eine solche Verbindung genutzt hat, werden ebenfalls weggelassen. Eine Regel bleibt erhalten, wenn Sie die Einstellungen der Wissensdatenbank ändern, und sie folgt der Art, wenn Sie sie umbenennen.

## Eine Regel für eine Art von Eintrag

Manchmal ist es einfacher, es für eine ganze **Art von Eintrag** zu sagen, zum Beispiel „Bestellung“, als für jede Verbindungsart.

1. Öffnen Sie in der Prüfung den Abschnitt **Quelle nach Eintragsart** (Schaltfläche **Anzeigen**).
2. Tippen Sie die Art ein, zum Beispiel **Bestellung**.
3. Wählen Sie die Quellen und klicken Sie **Regel speichern**.

Ab dann wird der Assistent gebeten, die Art jedes gefundenen Eintrags zu benennen. Einträge dieser Art aus einer Quelle, die die Regel nicht erlaubt, und die Verbindungen, die sie berühren, werden verworfen. Um eine Regel zu ändern, klicken Sie ihren Namen in der Liste an, ändern die Quellen und speichern erneut. **Entfernen** löscht die Regel. Es lassen sich bis zu 30 Regeln nach Eintragsart speichern.

{% hint style="warning" %}
Die Art wird vom Sprachmodell benannt. Es kann eine Art weglassen oder anders benennen, deshalb erfasst die Regel nicht jeden Eintrag. Prüfen Sie das Ergebnis, nachdem neue Dokumente gelesen wurden. Eine Regel auf eine Verbindungsart ist verlässlicher als eine Regel auf eine Art von Eintrag.
{% endhint %}

## Beispiel: Bestellungen nur aus der Tabelle

Der Einkauf exportiert **Bestellungen.csv** mit den Spalten Bestellnummer, Lieferant, Artikel und Menge. Rechnungen und E-Mails nennen Bestellungen in Sätzen wie „Die Bestellung PO-7781 wird bei der Müller GmbH bestellt“.

1. Öffnen Sie die Prüfung und die Verbindungsart **bestellt bei**.
2. Wählen Sie nur **Tabellen** und klicken Sie **Quelle speichern**.
3. Lesen Sie die Dokumente (neue, oder verarbeiten Sie vorhandene erneut).

In unserem Test mit erfundenen Daten stammten alle drei danach gefundenen Verbindungen dieser Art aus der Tabelle **Bestellungen.csv**. Derselbe Satz in den Rechnungen und E-Mails erzeugte keine Verbindung dieser Art. Jede Beispielverbindung zeigt das Abzeichen **Tabelle** und den Dateinamen, sodass Sie es nachprüfen können.

## Typische Fragen

| Frage | Antwort |
| --- | --- |
| Ich habe eine Regel gespeichert, aber alte Verbindungen sind noch da. | Eine Regel gilt für neue Verbindungen. Verarbeiten Sie die Dokumente erneut, um sie anzuwenden. |
| Ich möchte eine Einschränkung aufheben. | Wählen Sie alle Quellen und speichern Sie. |
| Wo sehe ich, woher eine Verbindung kommt? | In der Prüfung. Jede Beispielverbindung zeigt ihre Quelle als Abzeichen, mit dem Dateinamen. |
| Fehlen nach einer Regel Einträge im Graphbild? | Einträge, die nur über verworfene Verbindungen gefunden wurden, werden nicht gespeichert. Alle anderen bleiben. |

Siehe auch [Verbindungsarten prüfen](review-connection-types.md).
