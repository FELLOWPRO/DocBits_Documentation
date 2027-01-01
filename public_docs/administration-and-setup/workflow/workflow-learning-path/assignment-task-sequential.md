---
description: 'P1: Zuweisung, Aufgabe und sequenzielle Freigabe unterscheiden'
---

# P1: Zuweisung, Aufgabe und sequenzielle Freigabe unterscheiden

Eine **Dokumentzuweisung** bestimmt die aktuelle Zuständigkeit. Eine **Aufgabe** ist ein eigener Arbeitsauftrag. Eine **Benachrichtigung** informiert. Nichts davon ist bereits eine persönliche Genehmigung. Auch die Zuweisung an eine Gruppe belegt nicht die Zustimmung jedes Gruppenmitglieds.

Sequentielle Karten sammeln Empfänger und Reihenfolge für den Freigabeprozess. Das Beispiel verwendet Prüfer A mit Reihenfolge 10 und Prüfer B mit 20. Die geprüfte Abschlusslogik beginnt mit dem kleineren Wert. Der Übergang zu B folgt der verarbeiteten Benutzerentscheidung im Freigabeprozess; ein Wait-Knoten, der im Designer weiterläuft, führt diesen Übergang nicht selbst aus.

Vermeiden Sie eine direkte Zuweisung im selben Lauf, wenn Sie den ersten sequenziellen Empfänger erwarten: Die geprüfte Abschlusslogik kann diese erste Zuweisung überspringen, nachdem ein Dokument direkt zugewiesen wurde. Konfigurieren Sie bei Aufgaben `task_type`, Priorität, Empfänger und `send_email` unabhängig. Lassen Sie E-Mail für Übungen deaktiviert.

Die fachliche Abnahme benötigt A→genehmigen→B→genehmigen, eine Ablehnung durch A, einen fehlenden Empfänger und ein wiederholtes Auslösen. Eine Ablehnung muss den Abschlussexport verhindern; eine fehlgeschlagene Empfängerauflösung darf nicht als abgeschlossene Freigabe erscheinen. Prüfen Sie Dokumentzuständigkeit und Aufgabenbestand getrennt. Designer-Simulationen belegen keinen echten Benutzerübergang.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-two-step/v2/de.mp4" %}

**Video:** Zweistufige Genehmigung mit Entscheidungstabellen · 3:21 · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-two-step/v2/de.vtt)

<details>

<summary>Transkript</summary>

**Zwei Schritte, zwei Entscheidungstabellen** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-two-step/v2/de.mp4#t=0.25)

Eine zweistufige Genehmigung: zuerst die Genehmiger, die eine Entscheidungstabelle zurückgibt, dann eine Abschlussgruppe, die immer zuletzt kommt. Zwei Entscheidungstabellen, eine gibt Benutzer zurück, die andere eine Gruppe.

**Die Tabelle: wer, Rückgabeart und Priorität** · [0:15](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-two-step/v2/de.mp4#t=15.483)

Für die nacheinander folgende Zuweisung richten Sie die Entscheidungstabelle so ein: Jede Zeile gibt zurück, wer das Dokument bekommt, mit der Rückgabeart Benutzer oder Gruppe, und eine Priorität. Die Zuweisungskarte übernimmt nur Rückgaben der Art, auf die sie eingestellt ist, und die niedrigste Priorität kommt zuerst. Zeilen ohne Priorität bekommen die Priorität der Karte.

**Eine Kette: Tabelle, Zuweisung, Tabelle, Zuweisung** · [0:38](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-two-step/v2/de.mp4#t=38.483)

Setzen Sie jede Zuweisungskarte direkt hinter ihre eigene Entscheidungstabelle, in einer Kette: Tabelle, Zuweisung, Tabelle, Zuweisung. Beide Entscheidungstabellen speichern ihre Rückgaben.

**Jede Zuweisung direkt nach ihrer Tabelle** · [0:51](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-two-step/v2/de.mp4#t=51.55)

Ein Workflow behält nur das letzte Ergebnis einer Entscheidungstabelle. Jede Zuweisungskarte liest es, wenn sie läuft, also muss sie laufen, bevor die nächste Tabelle es ersetzt.

**Prioritäten bestimmen die Reihenfolge** · [1:02](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-two-step/v2/de.mp4#t=62.55)

Die Reihenfolge der Genehmigungen kommt aus den Prioritäten, nicht aus der Reihenfolge der Karten: die kleinste Zahl bekommt das Dokument zuerst. Geben Sie der Abschlussgruppe die höchste Zahl.

**Test: Genehmiger, dann die Gruppe** · [1:14](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-two-step/v2/de.mp4#t=74.583)

Der Test zeigt jede Karte als erfolgreich. Die erste Zuweisungskarte reiht die zwei Genehmiger ein, die zweite die Abschlussgruppe. Am Ende des Laufs gibt eine letzte Zuweisung das Dokument dem ersten von ihnen.

**Nebeneinander: funktioniert nicht** · [1:41](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-two-step/v2/de.mp4#t=101.75)

Dieser Aufbau funktioniert nicht. Zwei Pfade nebeneinander sehen gleich aus, aber der Workflow führt sie Schritt für Schritt aus: zuerst beide Tabellen, dann beide Zuweisungskarten.

**Die Genehmiger fehlen - ohne Fehler** · [1:52](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-two-step/v2/de.mp4#t=112.916)

Der Test führt zuerst beide Tabellen aus, dann beide Zuweisungskarten. Beide lesen das Ergebnis der zweiten Tabelle: Die Gruppe wird zweimal eingereiht, die Genehmiger gehen verloren. Jede Karte zeigt trotzdem Erfolg, nichts warnt Sie. Nutzen Sie die Kette.

**Ein fester letzter Genehmiger: Priorität 99** · [2:22](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-two-step/v2/de.mp4#t=142.716)

In einem Standard-Workflow kann ein fester Genehmiger immer zuletzt kommen: Weisen Sie die Benutzer der Entscheidungstabelle zu, dann fügen Sie eine Karte hinzu, die einen Benutzer mit hoher Priorität zuweist, zum Beispiel 99.

**Prioritäten der Tabelle niedriger halten** · [2:36](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-two-step/v2/de.mp4#t=156.716)

Die Prioritäten der Tabelle müssen unter dieser Zahl bleiben. Findet die Tabelle niemanden, stoppt der Workflow bei der Tabellenkarte und niemand wird zugewiesen. Ein Benutzer, den beide liefern, wird zweimal gefragt.

**Im Test prüfen** · [2:50](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-two-step/v2/de.mp4#t=170.85)

Ein Standard-Workflow testet eine Karte nach der anderen, also testen Sie dieselben Karten in einem Advanced Workflow. Die erste Zuweisungskarte reiht die Genehmiger der Tabelle ein, die zweite fügt den festen Benutzer hinzu. Ihre Prioritäten setzen ihn ans Ende.

</details>

## Karten und Beispielparameter

Diese Werte beschreiben einzelne Kartenparameter, nicht einen importierbaren vollständigen Workflow. Ersetzen Sie YOUR\_\* durch Ihre eigenen Testauswahlen. Die verborgene ID des Aufrufers verwaltet der Designer. Katalog: Dev, DocFlow 2.10.38, 21. Oktober 2026; prüfen Sie verfügbare Versionen und Berechtigungen in Ihrer eigenen Organisation.

### `action_assign_doc_to_user_sequential` · v2

Identität: `859b2ea5-27a9-41e4-b7f1-3cf8812b9343`

| Parameter | Typ / Auswahl | Beispiel              |
| --------- | ------------- | --------------------- |
| `user`    | `user:int`    | `"YOUR_TEST_USER_ID"` |
| `value`   | `value:int`   | `10`                  |

### `action_create_task_for_user_sequential` · v2

Identität: `548b3583-6a96-483f-8c66-7871d5b067fa`

| Parameter     | Typ / Auswahl         | Beispiel              |
| ------------- | --------------------- | --------------------- |
| `description` | `description:str`     | `"WF-TRAINING-001"`   |
| `task_type`   | `task / notification` | `"task"`              |
| `priority`    | `high / medium / low` | `"medium"`            |
| `send_email`  | `send_email:bool`     | `false`               |
| `value`       | `value:int`           | `20`                  |
| `user`        | `user:int`            | `"YOUR_TEST_USER_ID"` |
| `title`       | `title:str`           | `"WF-TRAINING-001"`   |

## Geschäftstestfälle

| Fall      | Eingabe / Aufbau   | Erwartetes Ergebnis        |
| --------- | ------------------ | -------------------------- |
| ASSIGN-01 | A:10; B:20         | A → APPROVE → B → APPROVE  |
| ASSIGN-02 | A → REJECT         | EXPORT=NO                  |
| ASSIGN-03 | recipient=∅        | FALLBACK                   |
| ASSIGN-04 | RUN-1 → RUN-2      | doppelte Ausführung prüfen |
| ASSIGN-05 | direct + sequential | erste Zuweisung prüfen    |

## Nachweise und Grenzen

Parameter und Verhalten wurden gegen den Dev-Katalog und die geprüfte Quellrevision kontrolliert. Die Geschäftstestfälle sind ein Abnahmeverfahren. Persönliche Genehmigungen, echte Datenänderungen und Zustellung wurden für dieses Kapitel nicht durchgeführt.

[Weiterlernen](./) · [Übungspaket](workflow-training-kit.md)
