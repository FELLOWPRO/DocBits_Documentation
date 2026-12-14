# Eine Wissensdatenbank einrichten

[Die erste Wissensbasis einrichten · Übung mit PDFs und Screenshots](knowledge-transfer.md)

Wenn Sie eine Wissensdatenbank anlegen, legen Sie fest, wie DocBits Ihre Dokumente liest. Diese Seite erklärt jede Auswahl mit einem Beispiel, damit Sie gleich beim ersten Mal die richtige treffen. Einiges lässt sich nicht mehr ändern, sobald die Wissensdatenbank Dokumente enthält.

{% hint style="info" %}
Im Dialog **Wissensdatenbank anlegen** sehen Sie zuerst nur den Namen. Öffnen Sie die Zeile **Erweitert**, um Typ, Indexierung, Beschreibung, Chunking und die weiteren Einstellungen unten zu sehen. Die Einstellungen einer bestehenden Wissensdatenbank öffnen Sie mit dem Zahnrad neben dem Reiter **Dokumente**.
{% endhint %}

## Schritt 1: Typ wählen

| Typ | Wählen Sie ihn, wenn | Beispiel |
| --- | --- | --- |
| **Dokumentenbasiert** | Sie Dateien haben, die Menschen lesen: Verträge, Richtlinien, Handbücher, Lieferscheine. | Ein Ordner mit Lieferantenverträgen. Sie fragen: „Welche Kündigungsfrist gilt im Vertrag mit Lieferant X?“ Die Antwort nennt den Vertrag. |
| **FAQ (Fragen und Antworten)** | Sie bereits eine Liste von Fragen mit festen Antworten haben. | Die Liste Ihres Supports: „Wie setze ich mein Passwort zurück?“ mit der freigegebenen Antwort. |

* **Dokumentenbasiert** liest ganze Dateien und teilt sie in Abschnitte. Das ist für die meisten Wissensdatenbanken richtig.
* **FAQ** ist für strukturierte Frage-Antwort-Listen, nicht für gewöhnliche Dokumente. Eine FAQ-Wissensdatenbank hat eigene **FAQ-Einstellungen** und bietet die Indexierung, das Chunking sowie die erweiterten und die Graph-Einstellungen unten nicht an.

{% hint style="warning" %}
Den Typ können Sie nicht mehr ändern, sobald die Wissensdatenbank Inhalt enthält.
{% endhint %}

## Schritt 2: Indexierung wählen

| Indexierung | Was sie tut | Wählen Sie sie, wenn |
| --- | --- | --- |
| **RAG-Suche** | Zerlegt jedes Dokument in Abschnitte und macht sie nach Bedeutung und Stichwort durchsuchbar. | Sie genaue Antworten aus bestimmten Abschnitten wollen: „Was steht in Klausel 7?“ |
| **Wiki-Wissensdatenbank** | Erstellt mithilfe des Sprachmodells verlinkte Zusammenfassungsseiten aus Ihren Dokumenten. | Sie einen Überblick und Zusammenhänge wollen: „Welche Produkte liefert dieser Lieferant?“ |

Sie können beide einschalten.

{% hint style="warning" %}
Die Indexierung können Sie nur ändern, solange die Wissensdatenbank leer ist. Haben Sie schon Dokumente hinzugefügt, müssen Sie die Wissensdatenbank erst leeren.
{% endhint %}

## Schritt 3: Wissensdatenbank beschreiben

Die **Beschreibung der Wissensdatenbank** (bis zu 200 Zeichen) sagt Menschen und Agenten, was darin liegt. Agenten lesen sie, um zu entscheiden, ob eine Frage zu dieser Wissensdatenbank gehört. Eine gute Beschreibung schickt die Fragen also an die richtige Stelle.

Eine gute Beschreibung nennt:

* das Thema („Lieferantenverträge 2023 bis 2026“),
* die Art der Dokumente („unterschriebene PDF-Verträge und Nachträge“),
* wofür sie nicht gedacht ist („keine Rechnungen, diese liegen in der Wissensdatenbank Rechnungen“).

**KI-generierte Beschreibung:** Laden Sie Dokumente hoch, warten Sie, bis deren Zusammenfassungen fertig sind, und nutzen Sie dann **KI-Beschreibung erzeugen**. DocBits schreibt die Beschreibung aus den Dokumenten. Ihren eigenen Text überschreibt sie nie; mit **Als Beschreibung übernehmen** kopieren Sie sie in das Beschreibungsfeld (sie wird auf 200 Zeichen gekürzt) und speichern. Die Karte zeigt außerdem Themen und typische Fragen sowie wann sie erzeugt wurde und aus wie vielen Dokumenten.

{% hint style="info" %}
Das Erzeugen braucht eine Unterorganisation. Arbeiten Sie in der übergeordneten Organisation, wählen Sie zuerst eine Unterorganisation. In der übergeordneten Organisation kann nichts angelegt oder hochgeladen werden.
{% endhint %}

## Schritt 4: Dokumentart wählen (Chunking)

DocBits zerlegt jedes Dokument in Abschnitte (Chunks). Zu kleine Abschnitte verlieren den Zusammenhang, zu große machen Antworten ungenau. Die Schaltflächen **Dokumentart** tragen für die häufigsten Fälle passende Werte ein. Sie können danach jeden Wert noch ändern.

| Dokumentart | So wird geteilt | Wählen Sie sie für |
| --- | --- | --- |
| **Standard** | Wählt die Strategie je Dokument. Kleine Abschnitte liefern ihren umgebenden Abschnitt mit. | Gemischte Dokumente. Beginnen Sie hier, wenn Sie unsicher sind. |
| **Scans** | Teilt nach Sätzen mit mehr Überlappung, weil Text aus Scans keine Überschriften hat. | Gescannte Briefe, Faxe, fotografierte Seiten. |
| **Lange Berichte** | Teilt an Überschriften in größere Abschnitte und liefert den umgebenden Abschnitt mit. | Geschäftsberichte, Prüfberichte, Handbücher mit Kapiteln. |
| **Tabellen / Excel** | Hält Tabellen zusammen, ohne Überlappung. Zusammenfassungen nennen das Blatt und jede Spalte. | Preislisten, Bestandslisten, Tabellen. |
| **Verträge** | Teilt an Klauseln und Überschriften mit Überlappung, damit eine Klausel ihren Zusammenhang behält. Deutsch und Englisch. | Verträge, AGB, Rahmenvereinbarungen. |
| **Benutzerdefiniert** | Erscheint automatisch, wenn Ihre Werte zu keiner Vorlage passen. DocBits nennt die ähnlichste Vorlage. | Alles, was Sie selbst angepasst haben. |

Unter **Chunking-Einstellungen** stellen Sie außerdem Abschnittsgröße, Überlappung, Parent-Child-Chunking und Sprachhinweise ein. Mit **Chunking-Vorschau** fügen Sie einen Beispieltext ein und sehen, wie er geteilt würde, ohne ein Dokument hochzuladen.

{% hint style="warning" %}
Prüfen Sie Ihre Werte nach dem Speichern der Chunking-Einstellungen. In früheren Tests wurde die Abschnittsgröße nicht immer übernommen.
{% endhint %}

## Schritt 5: Erweiterte Einstellungen

Alle sind optional. Sie verlängern die Verarbeitungszeit eines Dokuments.

| Einstellung | Was sie tut | Beispiel |
| --- | --- | --- |
| **KI-Fragengenerierung** | Schreibt beim Lesen des Dokuments verwandte Fragen zu jedem Abschnitt. Das hilft der Suche, einen Abschnitt auch bei anderer Formulierung zu finden. Die Verarbeitung dauert länger. Sie stellen Modell, Anzahl (1 bis 10) und Anweisungen ein. | Anweisung: „Formuliere die Fragen so, wie ein Einkäufer sie stellen würde.“ |
| **Automatisches Tagging** | Wählt nach dem Lesen passende Tags aus den vorhandenen Tags. Es legt nie Tags an oder löscht sie und kostet einen zusätzlichen Modellaufruf. Sie begrenzen die Tags je Dokument und können Dokumente überspringen, die schon Tags haben. | Die Tags „Vertrag“, „Rechnung“, „Angebot“ werden automatisch vergeben. |
| **Beschreibung der Wissensdatenbank automatisch erzeugen** | Hält die Beschreibung aktuell, nachdem Dokumente hinzugefügt, entfernt oder neu zusammengefasst wurden. | Eine Wissensdatenbank, die jede Woche wächst. |
| **Anweisungen für Tabellen-Metadaten** | Ergänzt die Zusammenfassungen von CSV- und Excel-Dateien um fachlichen Zusammenhang. | „Dies ist eine Preisliste. Beträge in EUR je 100 Stück.“ |

## Schritt 6: Wissensgraph

Der **Wissensgraph** ist eine eigene Einstellung. Er erscheint unter **Indexierung und Verarbeitung** nur, wenn Ihr Administrator die Funktion **Wissensgraph** für die Organisation eingeschaltet hat und Sie in einer Unterorganisation arbeiten. Schalten Sie **Entitäten-Beziehungs-Extraktion aktivieren** ein, liest DocBits den Text und findet die Dinge darin (Entitäten, zum Beispiel Firmen, Personen oder Produkte) und wie sie zusammenhängen (Beziehungen).

Beispiel: Aus dem Satz „Müller GmbH liefert die Pumpe P-200 an das Werk in Hamburg“ behält der Graph *Müller GmbH*, *Pumpe P-200* und *Hamburg* als Entitäten, mit den Beziehungen „liefert“ und „liegt in“.

Sie können die gesuchten Beziehungstypen eintragen, Anweisungen wie „Fokus auf Vertragsparteien, Beträge und Termine“ ergänzen und die Extraktion vorab mit einem Beispieltext testen.

{% hint style="info" %}
Das ist nicht dasselbe wie der Verweisgraph im Wiki. Der Wiki-Graph zeigt Verweise zwischen Wiki-Seiten. Der Wissensgraph zeigt Entitäten und Beziehungen, die aus Ihrem Text gewonnen wurden. Das Ergebnis sehen Sie im [Wissensgraph-Explorer](../knowledge-graph-explorer.md).
{% endhint %}

<figure><img src="../../.gitbook/assets/cb-knowledge-bases-de.png" alt="Reiter Wissensdatenbank mit der Schaltfläche Wissensdatenbank erstellen, einem Hinweis zu organisationsweiten Wissensbasen und Karten von Wissensdatenbanken mit ihrer Dokumentanzahl"><figcaption><p>Der Reiter Wissensdatenbank.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-kb-create-de.png" alt="Dialog Wissensdatenbank erstellen, Allgemeine Informationen, mit Name, Typ Dokumentbasiert oder FAQ (Fragen und Antworten), Indexierungsstrategie RAG-Suche oder Wiki-Wissensdatenbank und Beschreibung"><figcaption><p>Der Dialog „Wissensdatenbank erstellen“.</p></figcaption></figure>

## Nächste Schritte

* [Was ist die DocBits Wissensdatenbank?](what-is-the-knowledge-base.md)
* [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md)
* [Den richtigen Agenten wählen](choose-the-right-agent.md)
