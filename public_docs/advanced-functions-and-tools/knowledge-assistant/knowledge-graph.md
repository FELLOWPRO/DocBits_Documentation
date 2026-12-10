# Wissensgraph: was er leistet und wann Sie ihn einschalten

Ein **Wissensgraph** ist eine Landkarte der Dinge in Ihren Dokumenten und ihrer Verbindungen. Wenn Company Brain ein Dokument liest, kann es **Entitäten** (Firmen, Personen, Verträge, Bestellungen, Produkte) und die **Verbindungen** zwischen ihnen herausgreifen, zum Beispiel „Lieferant stellt Rechnung aus“ oder „Firma ist Bürge für Vertrag“. Wenn Sie eine Frage stellen, kann der Assistent diesen Verbindungen folgen und so verwandte Textstellen in anderen Dokumenten finden, die eine reine Textsuche nicht erreichen würde.

Der Schalter heißt **Extraktion von Entitäten und Beziehungen aktivieren** und steht in den Einstellungen einer Wissensdatenbank. Diese Seite erklärt, was er bewirkt, was er kostet und wie Sie das Ergebnis nutzen.

{% hint style="info" %}
Alle Beispiele auf dieser Seite verwenden **erfundene Demo-Daten**: fiktive Firmen, Vertragsnummern und Personen. Es sind keine Kundendaten.
{% endhint %}

## Wann er hilft

Der Graph lohnt sich, wenn sich Ihre Fragen auf **Beziehungen über Dokumente hinweg** richten:

* Welche Verträge hat eine Partei, und wer ist Bürge dafür?
* Welche Tochtergesellschaften sind an einer Vereinbarung beteiligt?
* Welche Berichte verweisen auf diesen Frachtbrief?

Bei Fragen nach einem einzelnen Wert in einem Dokument („Wie lang ist die Kündigungsfrist in Vertrag LV-2607-9239?“) bringt er wenig. Die normale Suche beantwortet sie ohne Graph, schneller und mit weniger Aufwand. Er ist auch kein Bericht: Summen und Filter über viele Dokumente („alle offenen Rechnungen über EUR 10.000“) kommen weiterhin aus dem DocBits-Dashboard.

{% hint style="warning" %}
**Der Graph kostet Zeit und Modellkapazität.** Ist er eingeschaltet, führt Company Brain für jeden Textabschnitt, den es liest, einen zusätzlichen Modellaufruf aus. Der Import von Dokumenten dauert länger und verbraucht mehr von Ihrem Modellkontingent. Schalten Sie ihn für Wissensdatenbanken ein, in denen Verbindungen wichtig sind, nicht für jede Wissensdatenbank.
{% endhint %}

## Zwei Schalter, zwei Personen

Zwei Einstellungen müssen eingeschaltet sein, bevor eine Wissensdatenbank einen Graphen aufbaut:

| Einstellung | Wer | Wo |
| --- | --- | --- |
| **Wissensgraph** (Funktion für die ganze Organisation) | Administrator | **Einstellungen** → **Module** → **Dokumentenintegration**, Karte **Company Brain**, **Funktionen**. Standardmäßig aus. Siehe [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md#company-brain-einschalten-administrator). |
| **Extraktion von Entitäten und Beziehungen aktivieren** (je Wissensdatenbank) | Jeder, der die Wissensdatenbank bearbeiten darf | Wissensdatenbank > **Einstellungen** (Zahnradsymbol) > **Wissensgraph** |

Fehlt der Abschnitt **Wissensgraph** in den Einstellungen einer Wissensdatenbank, ist die Funktion für Ihre Organisation ausgeschaltet, oder es steht kein Graphspeicher zur Verfügung. Fragen Sie Ihren Administrator.

## Für eine Wissensdatenbank einschalten

1. Öffnen Sie die Wissensdatenbank und wählen Sie ihre **Einstellungen** (Zahnradsymbol neben den Reitern **Dokumente** und **Graph**).
2. Öffnen Sie **Wissensgraph**.
3. Schalten Sie **Extraktion von Entitäten und Beziehungen aktivieren** ein.
4. Speichern Sie.

Weitere Einstellungen erscheinen, sobald er eingeschaltet ist:

| Einstellung | Was sie bewirkt |
| --- | --- |
| **Neue Verbindungsarten automatisch finden** | Der Assistent schlägt auch Verbindungsarten vor, die vorher niemand aufgelistet hat. Vorschläge bleiben ausgeblendet, bis Sie sie freigeben. Siehe [Verbindungsarten prüfen](review-connection-types.md). |
| **Zusätzliche Extraktionsanweisungen** | Sagen Sie dem Assistenten mit eigenen Worten, worauf er achten soll, bis zu 4000 Zeichen. Zum Beispiel: „Fokus auf Vertragsparteien, Beträge, Leistungstermine und Haftung.“ Der Assistent liefert sein Ergebnis weiterhin im festen Format, Ihr Text kann die Extraktion also nicht stören. |
| **Beziehungstypen** | Die Arten von Verbindungen, nach denen gesucht wird, zum Beispiel `works_at` oder `issues`. Geben Sie sie selbst ein oder lassen Sie den Assistenten einige vorschlagen. |
| **Beispieltext** | Ein kurzer eigener Text, an dem Sie die Einstellungen ausprobieren. **Extraktion starten** zeigt die Entitäten und Verbindungen, die der Assistent darin findet. Prüfen Sie damit Ihre Anweisungen, bevor Sie viele Dokumente lesen lassen. |

Schalten Sie die Extraktion **aus**, werden der Beispieltext und die Liste der Beziehungstypen geleert. Ihre zusätzlichen Anweisungen bleiben für das nächste Mal erhalten.

## Was mit bereits vorhandenen Dokumenten passiert

Die Einstellung gilt für Dokumente, die **ab jetzt** gelesen werden. Ändern Sie sie in einer Wissensdatenbank, die bereits Dokumente enthält, fragt DocBits, ob der **Index neu aufgebaut** werden soll: Alle vorhandenen Dokumente werden mit der neuen Einstellung erneut gelesen. Wählen Sie **Bestätigen**, um zu starten, oder **Abbrechen**, um die Dokumente unverändert zu lassen. Wenn Sie abbrechen, können Sie den Neuaufbau später über **Datenquellen** starten.

Ein Neuaufbau liest jedes Dokument erneut. Bei vielen Dokumenten dauert das eine Weile und verbraucht Modellkapazität wie der erste Import.

{% hint style="info" %}
Die **Indexierungsstrategie** mit ihren Optionen **RAG-Suche** und **Wiki-Wissensdatenbank** lässt sich nicht mehr ändern, sobald eine Wissensdatenbank Dokumente enthält, weil alle Dokumente neu indexiert werden müssten. Der Wissensgraph ist eine eigene Einstellung und bietet den oben beschriebenen Neuaufbau an.
{% endhint %}

## Das Ergebnis nutzen

* **Reiter Graph.** Öffnen Sie den Reiter **Graph** der Wissensdatenbank, um die Entitäten und ihre Verbindungen als Bild zu sehen.
* **Chat.** Die Suche folgt Verbindungen automatisch. Wählen Sie für Fragen zu Beziehungen den Agenten **Knowledge Graph Expert**. Er schlägt die Entität im Graphen nach und prüft dann jeden Namen, jede Nummer und jedes Datum an den Originalstellen. Siehe [Den richtigen Agenten wählen](choose-the-right-agent.md).
* **Prüfen.** Prüfen Sie vorgeschlagene Verbindungsarten und die Quellen von Verbindungen, wie in [Verbindungsarten prüfen](review-connection-types.md) und [Festlegen, woher eine Verbindung kommt](set-connection-source.md) beschrieben.

## Nicht mit dem Wiki-Graphen verwechseln

Das **Wiki** einer Wissensdatenbank hat ein eigenes Bild, das zeigt, welche Wiki-Seiten aufeinander verweisen. Das ist eine Verknüpfungskarte zwischen Seiten. Der Wissensgraph auf dieser Seite zeigt Entitäten und Verbindungen, die der Assistent **in Ihren Dokumenten gefunden** hat. Beide hängen nicht voneinander ab.

## Grenzen

* Der Graph ist nur so gut wie die Extraktion. Der Assistent kann eine Verbindung übersehen oder eine Entität in zwei Dokumenten unterschiedlich benennen. Prüfen Sie immer die Quellstelle, bevor Sie sich auf eine Verbindung verlassen.
* Ohne Graph fällt **Knowledge Graph Expert** auf eine Textsuche zurück und sagt das auch.
* Der Graph gibt keine Rechtsberatung und trifft keine Freigabe-, Zahlungs- oder Compliance-Entscheidung.

## Typische Fragen

| Frage | Antwort |
| --- | --- |
| Ich sehe **Wissensgraph** nicht in den Einstellungen. | Die Funktion **Wissensgraph** ist für Ihre Organisation ausgeschaltet, oder es steht kein Graphspeicher zur Verfügung. Fragen Sie Ihren Administrator. |
| Ich habe ihn eingeschaltet, aber der Reiter Graph ist leer. | Die Einstellung gilt für Dokumente, die ab jetzt gelesen werden. Laden Sie neue Dokumente hoch oder bestätigen Sie den Neuaufbau für die vorhandenen. Warten Sie, bis der Status der Dokumente **Abgeschlossen** lautet. |
| Warum ist der Import jetzt langsamer? | Der Assistent führt für jeden Textabschnitt einen zusätzlichen Modellaufruf aus. Schalten Sie die Extraktion für Wissensdatenbanken aus, in denen Sie keine Verbindungen brauchen. |
| Kann ich **RAG-Suche** oder **Wiki-Wissensdatenbank** später ändern? | Nicht, sobald die Wissensdatenbank Dokumente enthält. Legen Sie eine neue Wissensdatenbank an oder leeren Sie die vorhandene zuerst. |
| Ersetzt der Graph das Dashboard? | Nein. Summen und Filter über viele Dokumente kommen aus dem DocBits-Dashboard. |

Siehe auch [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md) und [Modelle, Grenzen und Glossar](models-limits-glossary.md).
