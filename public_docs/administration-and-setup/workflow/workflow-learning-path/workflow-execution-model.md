---
description: >-
  Ausführungsereignisse, Bedingungen, Ausführungsreihenfolge, Tests und
  Aktivierung von Workflows unterscheiden.
---

# Wann läuft mein Workflow?

Ein Workflow benötigt ein Ausführungsereignis und passende Bedingungen. **Document type is Invoice** wählt Dokumente aus; es bedeutet nicht, dass jede Änderung an einer Rechnung automatisch einen weiteren Lauf startet.

<figure><img src="../../../.gitbook/assets/workflow-execution-de-v3.png" alt="Schematische Beispiele: Eine lineare Standard-Folge führt Aktionen nur aus, wenn ihre Bedingungen erfüllt sind; andernfalls endet diese Folge. Ein Advanced-Bedingungsknoten kann getrennte konfigurierte Ergebnispfade verwenden. Ein Pfad wird nur mit Verbindung fortgesetzt. Optionale Standard-Verzweigungen sind nicht dargestellt; dies ist kein Screenshot der DocBits-Oberfläche."><figcaption><p>Schematische Beispiele: Eine lineare Standard-Folge führt Aktionen nur aus, wenn ihre Bedingungen erfüllt sind; andernfalls endet diese Folge. Ein Advanced-Bedingungsknoten kann getrennte konfigurierte Ergebnispfade verwenden. Ein Pfad wird nur mit Verbindung fortgesetzt. Optionale Standard-Verzweigungen sind nicht dargestellt; dies ist kein Screenshot der DocBits-Oberfläche.</p></figcaption></figure>

## Vom Ereignis zur Aktion

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-start/v1/en.mp4" %}

**Video:** Wann ein Workflow startet · 0:42 · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-start/v1/en.vtt)

<details>

<summary>Transkript</summary>

**Eine Statusänderung startet die Workflows** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-start/v1/en.mp4#t=0.25)

Workflows starten, wenn sich der Status eines Dokuments ändert. Das erste Mal ist der Fall, wenn ein neues Dokument bereit zur Validierung wird. Die Workflows laufen im Hintergrund, und während sie laufen, ist das Dokument gesperrt.

**Workflow In Progress: das Dokument ist gesperrt** · [0:15](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-start/v1/en.mp4#t=15.583)

Im Dokument-Dashboard zeigt das Dokument Workflow In Progress. Es lässt sich nicht öffnen, damit niemand es ändert, während ein Workflow daran arbeitet.

**Fertig: der Status ist zurück** · [0:26](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-start/v1/en.mp4#t=26.683)

Wenn die Workflows fertig sind, aktualisiert sich das Dashboard von selbst: Das Dokument zeigt wieder seinen Status und öffnet sich wie gewohnt. Um zu sehen, was die Workflows getan haben, öffnen Sie das Menü des Dokuments und wählen Workflow logs.

</details>

1. Prüfen Sie Organisation, Berechtigungen, Workflow-Modul und bei Advanced zusätzlich die Advanced-Freigabe.
2. Bestimmen Sie den Anlass: dokumentbezogene Verarbeitung, expliziter manueller Aufruf oder ein unterstützter Ereignis-Trigger. Verwenden Sie nur Trigger, die der Kartenkatalog Ihrer Version tatsächlich anbietet.
3. Im Standard Workflow müssen When und alle And-Bedingungen zutreffen. Eine falsche Bedingung beendet diese Kartenfolge.
4. Im Advanced Workflow bestimmen Einstieg und verbundene Ergebnisausgänge den Weg. Eine falsche And-Bedingung kann über Orange weiterlaufen; Rot behandelt einen Auswertungsfehler.
5. Prüfen Sie das Ergebnis am richtigen Ort: Testantwort, gespeicherter Lauf, Dokument oder angeschlossenes Zielsystem.

**Start** dient als manueller Einstieg. Das Übungspaket verwendet einen When-Einstieg für Invoice und eine exakte Trainingsrechnungsnummer und erfüllt damit die Anforderungen der aktuellen Oberfläche. Importieren Sie es deaktiviert und testen Sie manuell. Ein erfolgreicher manueller Test belegt keinen automatischen Dokumentereignis-Trigger.

## Speichern, Testen und Aktivieren

| Zustand        | Bedeutung                                                                                             |
| -------------- | ----------------------------------------------------------------------------------------------------- |
| Lokaler Entwurf | Eine Browserkopie ersetzt kein Speichern auf dem Server.                                             |
| Gespeichert    | Die Konfiguration ist vorhanden. Prüfen Sie die Aktivierung getrennt; das Speichern einer neuen Regel kann sie bereits aktivieren. |
| Advanced-Test  | Wertet den aktuellen Graphen einschließlich ungespeicherter Änderungen aus. Dokumentaktionen werden im Testmodus simuliert. |
| Aktiviert      | Die Regel kann für ihr passendes Ausführungsereignis berücksichtigt werden. Testen Sie dieses Ereignis getrennt. |

Der Test Manager und der Advanced-Testdialog sind unterschiedliche Ausführungsoberflächen. Ein Statusvergleich allein bestätigt keine Zuweisung, keine Benachrichtigung und keine Exportzustellung. Prüfen Sie die Nebenwirkungen der ausgewählten Testoberfläche, bevor Sie gegen echte Dokumente laufen.

## Mehrere Workflows und wiederholte Ausführung

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/de.mp4" %}

**Video:** Ausführungsreihenfolge von Workflows · 1:14 · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/de.vtt)

<details>

<summary>Transkript</summary>

**Niedrige Zahlen laufen zuerst** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/de.mp4#t=0.25)

Erreicht ein Dokument einen Status, läuft jeder aktive Workflow, der passt, einer nach dem anderen. Die Spalte Workflow-Ausführungsreihenfolge legt die Folge fest: niedrigere Zahlen laufen zuerst.

**Reihenfolge bearbeiten** · [0:14](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/de.mp4#t=14.716)

Zum Ändern öffnen Sie die Aktionen eines Workflows und wählen Workflow-Ausführungsreihenfolge bearbeiten. Geben Sie eine Zahl von null bis tausend ein. Neue Workflows starten bei fünfhundert, und Workflows mit derselben Zahl laufen alphabetisch.

**Jeder sieht, was die vorherigen taten** · [0:30](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/de.mp4#t=30.05)

Die Reihenfolge zählt, weil jeder Workflow mit dem arbeitet, was die vorherigen hinterlassen haben. Ein späterer Workflow sieht die Felder, die ein früherer gesetzt hat. Karten handeln sofort, auch wenn sie das Dokument zuweisen oder exportieren. Nur die sequenziellen Zuweisungskarten, die Export-Karte mit Warteschlange und DocOperator-Prompts warten, bis der letzte Workflow gelaufen ist. Und endet ein Workflow mit einer gescheiterten Bedingung oder einem Fehler, laufen die nächsten trotzdem.

**Erst vorbereiten, dann entscheiden** · [0:58](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/de.mp4#t=58.25)

Ein einfaches Schema: Workflows, die Daten vorbereiten, etwa Felder setzen, bekommen niedrige Zahlen, und Workflows, die das Dokument prüfen, weiterleiten oder genehmigen, höhere. Lassen Sie Lücken, damit neue Workflows dazwischen passen.

</details>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/de.mp4" %}

**Video:** Ausführungslimits von Workflows · 0:48 · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/de.vtt)

<details>

<summary>Transkript</summary>

**Ausführungslimit erreicht** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/de.mp4#t=0.25)

Ein Workflow kann auf demselben Dokument nur begrenzt oft laufen. Hat ein Workflow dieses Limit erreicht, steht das oben in den Workflow-Logs des Dokuments.

**Das rote Symbol markiert den Workflow** · [0:13](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/de.mp4#t=13.183)

Jeder Lauf eines Workflows, der das Limit erreicht hat, trägt dieses rote Symbol neben seinem Namen. Fahren Sie darüber, um den Grund zu sehen.

**Pro Workflow und Dokument** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/de.mp4#t=23.183)

Das Limit zählt die Läufe eines Workflows auf einem Dokument. Ist es erreicht, wird dieser Workflow für dieses Dokument übersprungen, alle anderen Workflows laufen weiter.

**Herausfinden, warum er so oft lief** · [0:34](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/de.mp4#t=34.35)

Erreicht ein Workflow das Limit, sehen Sie in seinen Logs nach, warum er so oft lief. Prüfen Sie zum Beispiel, ob er etwas ändert, das ihn erneut startet, und grenzen Sie seine Bedingungen so ein, dass er nur läuft, wenn er soll.

</details>

Kleinere Werte der **Ausführungsreihenfolge** laufen zuerst. Beispiel: Workflow 100 bereitet ein Feld vor; Workflow 200 prüft dessen Wert. Verwenden Sie unterschiedliche Werte und bestätigen Sie die tatsächlich gelesenen Daten in einem neuen Lauf. Die Position einer Advanced-Karte auf der Zeichenfläche bestimmt keine Ausführungsreihenfolge.

**Change Status to → Trigger Workflows** kann eine weitere Ausführung anstoßen. **Run Workflow** ruft einen ausgewählten Workflow auf. Beide Mechanismen benötigen bewusst gesetzte Bedingungen; keine dieser beiden garantiert eine einmalige Ausführung. Begrenzen Sie Aufgaben und Exporte über einen fachlichen Bearbeitungszustand und prüfen Sie den zweiten Lauf ausdrücklich. Ein Erledigt-Merkmal allein ist kein allgemeiner Schutz vor gleichzeitiger Doppelverarbeitung.

Weiter mit dem [Advanced-Geschäftsfall](advanced-workflow-case-study.md), dem [Übungspaket](workflow-training-kit.md) und der [Fehlerdiagnose](workflow-troubleshooting.md).

## WF-01: Übung und Abnahme

Notieren Sie für Ihre Regel Ausführungsereignis, Filter, Aktivzustand und Kartenversion. Prüfen Sie zwei aufeinanderfolgende Läufe und die Reihenfolge 100/200 mit einem tatsächlich gelesenen Folgefeld. Trennen Sie eine erwartete Folgeausführung von einem beobachteten Lauf.

[Lernweg](./)
