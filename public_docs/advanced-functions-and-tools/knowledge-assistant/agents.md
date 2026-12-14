# Agenten

[12 Praxisfälle mit mehreren Agenten](multi-agent-use-cases.md)

[Multi-Agenten im Einsatz](multi-agent.md)

[Die Prüfung an einen Agenten übergeben · Übung mit PDFs und Screenshots](knowledge-transfer.md)

Ein Agent ist ein Spezialist mit festen Anweisungen und festen Wissensbasen. Sie wählen ihn im **Chat**, und derselbe Agent kann in einer Automatisierung laufen. Company Brain bringt integrierte Agenten mit, die Branchenvorlagen ergänzen je drei weitere, und Sie können eigene anlegen.

## Die Agentenliste

Öffnen Sie **Company Brain** → **Agenten**. Die Reiter **Alle**, **Mit Stern**, **Zuletzt verwendet** und **Arbeitsbereich** filtern die Liste. Die Karten sind gruppiert:

* **Integriert:** die Agenten, die mit Company Brain kommen: **Standard**, **Gründlich**, **Wiki Questioner** und **DocBits Data Analyst**. [Den richtigen Agenten wählen](choose-the-right-agent.md) erklärt, wie sie sich unterscheiden.
* **Von mir erstellt:** Ihre eigenen Agenten.
* **Arbeitsbereich · Andere Mitglieder:** Agenten Ihrer Kolleginnen und Kollegen und der Branchenvorlagen.

<figure><img src="../../.gitbook/assets/cb-agents-de.png" alt="Reiter Agenten mit den Schaltflächen Agent erstellen und Mit Assistent erstellen, den Filtern Alle, Mit Stern, Zuletzt verwendet und Arbeitsbereich und Karten der integrierten Agenten"><figcaption><p>Die Agentenliste mit den integrierten Agenten.</p></figcaption></figure>

Jede Karte zeigt den Namen, eine kurze Beschreibung, wer den Agenten nutzen darf (zum Beispiel **Organisationsweit**) und Symbole dafür, was er nutzen kann, etwa Wissensbasen.

## Einen Agenten in einem Satz beschreiben

1. Wählen Sie **Mit Assistent erstellen**.
2. Schreiben Sie, wen der Agent unterstützt und was er tun soll. Das Feld **Aufgabenbeschreibung** nimmt bis zu 2000 Zeichen. Der Hinweis auf dem Bildschirm gibt ein Beispiel: ein Support-Agent, der Produktfragen anhand unserer Wissensdatenbank beantwortet, Quellen nennt und fehlende Informationen eingesteht.
3. Wählen Sie **Mit Assistent fortfahren**. Der Assistent wählt die Ressourcen aus und erstellt den Agenten. Mit **Manuell konfigurieren** füllen Sie stattdessen alles selbst aus.

<figure><img src="../../.gitbook/assets/cb-agent-describe-de.png" alt="Dialog Beschreiben Sie Ihren Agenten mit dem Feld Aufgabenbeschreibung und den Schaltflächen Manuell konfigurieren und Mit Assistent fortfahren"><figcaption><p>Der Dialog „Beschreiben Sie Ihren Agenten“.</p></figcaption></figure>

Prüfen Sie das Ergebnis, bevor Sie sich darauf verlassen. Öffnen Sie den neuen Agenten und sehen Sie sich die Wissensbasen und Anweisungen an, die der Assistent gewählt hat. Ändern Sie, was nicht passt.

## Einen Agenten von Hand anlegen

Wählen Sie **Agent erstellen**. Der Editor hat diese Bereiche:

| Bereich | Was Sie festlegen |
| --- | --- |
| Grundangaben | Den Ausführungsmodus (Standard oder Gründlich), den Agententyp (eine Vorgabe, die Anweisungen, Werkzeugliste und empfohlene Wissensbasen ausfüllt), Name, Beschreibung und das Langzeitgedächtnis. |
| Prompts | Die Anweisungen des Agenten. |
| Konversation | Wie der Agent ein Gespräch führt. |
| Fragevorschläge | Vorgeschlagene Fragen für den Beginn eines Chats. |
| Wissensdatenbank | Aus welchen Wissensbasen der Agent liest. |
| Werkzeuge | Welche Werkzeuge der Agent nutzen darf. |

Schreiben Sie die Anweisungen so, dass der Agent die Quelle jedes Werts nennt und „nicht in den Unterlagen“ antwortet, wenn ein Wert fehlt. Die Agenten der Branchenvorlagen folgen diesen Regeln und können als Vorbild dienen.

## Mehrere Agenten eine Aufgabe teilen lassen

Sie können in einer Aufgabe mehrere Agenten mit ihren Teilaufträgen nennen. Der DocBits-Assistent gibt jeden Teil an den genannten Agenten weiter, und die Agenten arbeiten mit ihren eigenen Modellen und Wissensbasen. Zum Beispiel: „Frage den Agenten Klausel-Auskunft nach der Kündigungsfrist von Vertrag X und den Agenten Vertragsparteien-Auskunft nach allen Parteien des Vertrags. Fasse dann beides in einer Antwort mit den Quellen zusammen.“

Das funktioniert im Chat und in einer Automatisierung. In einer Automatisierung wählen Sie einen Agenten nicht in einem Feld, sondern nennen die Agenten im Aufgabentext. Siehe [Automatisierungen](automations.md).

<!-- Belegstand: Delegation an benannte Agenten ist im Code und in den Oberflächentexten belegt (agent.ts: "To delegate work, name the agents and their assignments in the task", "Delegated agents use their own models", "Delegated task"). Ein Lauf mit zusammengeführter Antwort ist im Browser noch nicht abgenommen (Gate G3 der Video-Skripte). Vor dem Veröffentlichen von Beispielantworten prüfen. -->

## Wer einen Agenten nutzen darf

Unter **Organisationsweit** ist ein Agent für alle in der Organisation sichtbar. In einer Unterorganisation sehen Sie die Agenten dieser Unterorganisation. Siehe [Administration](administration.md#unterorganisationen).

## Tipps

* Geben Sie dem Agenten einen klaren Namen und eine Beschreibung, die sagt, für welche Dokumente er gedacht ist. Ihre Kolleginnen und Kollegen wählen nach der Beschreibung.
* Ein Agent, eine Aufgabe. Legen Sie lieber einen zweiten Agenten an, als dem ersten eine zweite Aufgabe zu geben.
* Beginnen Sie mit **Standard**. Wechseln Sie zu **Gründlich**, wenn Antworten Vergleiche über mehrere Dokumente brauchen.
