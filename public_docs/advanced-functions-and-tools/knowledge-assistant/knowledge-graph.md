# Wissensgraph: was er leistet und wann Sie ihn einschalten

[Den Wissensgraphen einschalten](choose-the-right-agent/knowledge-graph-expert.md)

[Eigene Informationen und Verbindungen herausarbeiten · Übung mit PDFs und Screenshots](knowledge-transfer.md)

Ein **Wissensgraph** ist eine Karte der Dinge in Ihren Dokumenten und ihrer Verbindungen. Beim Lesen eines Dokuments kann Company Brain **Entitäten** (Firmen, Personen, Verträge, Bestellungen, Produkte) und die **Verbindungen** dazwischen herausgreifen, zum Beispiel „Lieferant stellt Rechnung aus“ oder „Firma bürgt für Vertrag“. Stellen Sie eine Frage, kann der Assistent diesen Verbindungen folgen und so zugehörige Stellen in anderen Dokumenten finden, die eine einfache Textsuche nicht erreicht.

Der Schalter heißt in den Einstellungen einer Wissensbasis **Entitäten-Beziehungs-Extraktion aktivieren**. Diese Seite erklärt, was er tut, was er kostet und wie Sie das Ergebnis nutzen.

{% hint style="info" %}
Alle Beispiele auf dieser Seite verwenden **erfundene Demo-Daten**: fiktive Firmen, Vertragsnummern und Personen. Es sind keine Kundendaten.
{% endhint %}

## Wann er hilft

Der Graph lohnt sich, wenn Ihre Fragen **Beziehungen über Dokumente hinweg** betreffen:

* Welche Verträge hat eine Partei, und wer bürgt dafür?
* Welche Tochtergesellschaften sind an einer Vereinbarung beteiligt?
* Welche Berichte verweisen auf diesen Frachtbrief?

Für Fragen nach einem Wert in einem Dokument („Wie lang ist die Kündigungsfrist in Vertrag LV-2607-9239?“) bringt er wenig. Die normale Suche beantwortet diese ohne Graph, schneller und mit weniger Aufwand. Er ist auch kein Bericht: Summen und Filter über viele Dokumente („alle offenen Rechnungen über 10.000 EUR“) kommen weiterhin aus dem DocBits-Dashboard.

{% hint style="warning" %}
**Der Graph kostet Zeit und Modellkapazität.** Ist er eingeschaltet, macht Company Brain für jeden gelesenen Textabschnitt einen zusätzlichen Modellaufruf. Der Import von Dokumenten dauert länger und verbraucht mehr von Ihrem Modellkontingent. Schalten Sie ihn für Wissensbasen ein, in denen Verbindungen zählen, nicht für jede Wissensbasis.
{% endhint %}

## Zwei Schalter, zwei Personen

Zwei Einstellungen müssen an sein, damit eine Wissensbasis einen Graphen aufbaut:

| Einstellung | Wer | Wo |
| --- | --- | --- |
| **Wissensgraph** (Funktion für die ganze Organisation) | Administrator | **Company Brain** → **Einstellungen** → **Organisation** → **Funktionen**. Standardmäßig aus. Siehe [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md#company-brain-einschalten-administrator). |
| **Entitäten-Beziehungs-Extraktion aktivieren** (je Wissensbasis) | Wer die Wissensbasis bearbeiten darf | Wissensbasis > **Einstellungen** (Zahnradsymbol) > Wissensgraph |

Fehlt der Bereich Wissensgraph in den Einstellungen einer Wissensbasis, ist die Funktion für Ihre Organisation aus, oder es steht kein Graphspeicher zur Verfügung. Fragen Sie Ihren Administrator.

## Für eine Wissensbasis einschalten

1. Öffnen Sie die Wissensbasis und wählen Sie ihre **Einstellungen** (Zahnradsymbol neben den Reitern **Dokumente** und **Graph**).
2. Öffnen Sie den Bereich Wissensgraph.
3. Schalten Sie **Entitäten-Beziehungs-Extraktion aktivieren** ein.
4. Speichern Sie.

Sobald er an ist, erscheinen weitere Einstellungen:

| Einstellung | Was sie tut |
| --- | --- |
| Neue Verbindungsarten automatisch finden | Der Assistent schlägt auch Verbindungsarten vor, die vorher niemand aufgelistet hat. Vorschläge bleiben verborgen, bis Sie sie freigeben. Siehe [Verbindungsarten prüfen](review-connection-types.md). |
| Zusätzliche Extraktionsanweisungen | Sagen Sie dem Assistenten in eigenen Worten, wonach er suchen soll, bis zu 4000 Zeichen. Zum Beispiel: „Fokus auf Vertragsparteien, Beträge, Leistungstermine und Haftungen.“ Der Assistent liefert sein Ergebnis weiterhin im festen Format, Ihr Text kann die Extraktion also nicht zerstören. |
| Beziehungstypen | Die Arten von Verbindungen, nach denen gesucht wird, zum Beispiel `works_at` oder `issues`. Tragen Sie sie selbst ein oder lassen Sie den Assistenten welche vorschlagen. |
| Beispieltext | Ein kurzer eigener Text, an dem Sie die Einstellungen ausprobieren. Die Schaltfläche zum Starten der Extraktion zeigt die Entitäten und Verbindungen, die der Assistent darin findet. Prüfen Sie so Ihre Anweisungen, bevor Sie viele Dokumente lesen. |

Schalten Sie die Extraktion **aus**, werden der Beispieltext und die Liste der Beziehungstypen geleert. Ihre zusätzlichen Anweisungen bleiben für das nächste Mal erhalten.

## Was mit bereits vorhandenen Dokumenten geschieht

Die Einstellung gilt für Dokumente, die **ab jetzt** gelesen werden. Ändern Sie sie in einer Wissensbasis, die schon Dokumente enthält, fragt DocBits, ob der **Index neu aufgebaut** werden soll: Es liest dann alle vorhandenen Dokumente mit der neuen Einstellung noch einmal. Mit der Bestätigung starten Sie den Neuaufbau, mit dem Abbrechen bleiben die Dokumente, wie sie sind. Brechen Sie ab, können Sie den Neuaufbau später unter **Datenquellen** starten.

Ein Neuaufbau liest jedes Dokument erneut. Bei vielen Dokumenten dauert das eine Weile und verbraucht Modellkapazität wie der erste Import.

{% hint style="info" %}
Die **Indexierungsstrategie** mit den Optionen **RAG-Suche** und **Wiki-Wissensdatenbank** lässt sich nicht mehr ändern, sobald eine Wissensbasis Dokumente enthält, weil alle Dokumente neu indexiert werden müssten. Der Wissensgraph ist eine eigene Einstellung und bietet den oben gezeigten Neuaufbau an.
{% endhint %}

## Das Ergebnis nutzen

* **Reiter Graph.** Öffnen Sie den Reiter **Graph** der Wissensbasis, um die Entitäten und ihre Verbindungen als Bild zu sehen.
* **Chat.** Die Suche folgt Verbindungen automatisch. Für Fragen zu Beziehungen wählen Sie den Agenten **Wissensgraph-Experte**. Er sucht die Entität im Graphen und prüft dann jeden Namen, jede Nummer und jedes Datum an den Originalstellen. Siehe [Den richtigen Agenten wählen](choose-the-right-agent.md).
* **Prüfung.** Prüfen Sie vorgeschlagene Verbindungsarten und die Quellen von Verbindungen wie in [Verbindungsarten prüfen](review-connection-types.md) und [Festlegen, woher eine Verbindung kommt](set-connection-source.md) beschrieben.

## Nicht mit dem Wiki-Graphen verwechseln

Das **Wiki** einer Wissensbasis hat ein eigenes Bild, das zeigt, welche Wiki-Seiten aufeinander verweisen. Das ist eine Verweiskarte zwischen Seiten. Der Wissensgraph auf dieser Seite zeigt Entitäten und Verbindungen, die der Assistent **in Ihren Dokumenten gefunden** hat. Beide hängen nicht voneinander ab.

## Grenzen

* Der Graph ist nur so gut wie die Extraktion. Der Assistent kann eine Verbindung übersehen oder eine Entität in zwei Dokumenten verschieden benennen. Prüfen Sie immer die Quellenstelle, bevor Sie sich auf eine Verbindung verlassen.
* Ohne Graph fällt **Wissensgraph-Experte** auf eine Textsuche zurück und sagt das.
* Der Graph gibt keine Rechtsberatung und trifft keine Freigabe-, Zahlungs- oder Compliance-Entscheidung.

## Typische Fragen

| Frage | Antwort |
| --- | --- |
| Ich sehe in den Einstellungen keinen Wissensgraph-Bereich. | Die Funktion **Wissensgraph** ist für Ihre Organisation aus, oder es steht kein Graphspeicher zur Verfügung. Fragen Sie Ihren Administrator. |
| Ich habe ihn eingeschaltet, aber der Reiter Graph ist leer. | Die Einstellung gilt für Dokumente, die ab jetzt gelesen werden. Laden Sie neue Dokumente hoch oder akzeptieren Sie den Neuaufbau für die vorhandenen. Warten Sie, bis der Status der Dokumente **Completed** ist. |
| Warum ist der Import jetzt langsamer? | Der Assistent macht für jeden Textabschnitt einen zusätzlichen Modellaufruf. Schalten Sie die Extraktion für Wissensbasen aus, in denen Sie keine Verbindungen brauchen. |
| Kann ich **RAG-Suche** oder **Wiki-Wissensdatenbank** später ändern? | Nicht, sobald die Wissensbasis Dokumente enthält. Legen Sie eine neue Wissensbasis an oder leeren Sie die vorhandene zuerst. |
| Ersetzt der Graph das Dashboard? | Nein. Summen und Filter über viele Dokumente kommen aus dem DocBits-Dashboard. |

Siehe auch [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md) und [Modelle, Grenzen und Glossar](models-limits-glossary.md).
