# Status auf … ändern

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v1.png" alt="Workflow card Status: Change Status to Status, version 1" width="634"><figcaption><p>Version 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v2.png" alt="Workflow card Status: Change Status to Status, version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v3.png" alt="Workflow card Status: Change Status to Status, trigger Workflows, version 3" width="634"><figcaption><p>Version 3</p></figcaption></figure>

## Zweck

Die Workflow-Karte **Change Status to** setzt das Dokument auf einen neuen Status, zum Beispiel um es an die Freigabe weiterzuleiten oder es als abgelehnt zu kennzeichnen. Sie finden sie im workflow designer unter **Then → Status**.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/de.mp4" %}

**Video:** Karte Status ändern und Schleifenschutz · 0:44 · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/de.vtt)

<details>

<summary>Transkript</summary>

**Change status** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/de.mp4#t=0.25)

Die Karte Change status setzt das Dokument auf einen neuen Status, zum Beispiel Rejected.

**Trigger workflows** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/de.mp4#t=10.116)

Trigger workflows legt fest, was als Nächstes passiert. Wenn es eingeschaltet ist und der neue Status einer ist, der Workflows startet, etwa Ready for validation, laufen die Workflows für dieses Dokument erneut.

**Aus: keine Schleife** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/de.mp4#t=23.05)

Wenn ein Workflow einen Status setzt, der denselben Workflow erneut startet, kann er in einer Schleife laufen. Schalten Sie Trigger workflows aus, wenn die Statusänderung keine Workflows starten soll.

**Beispiel: ablehnen, kein neuer Start** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/de.mp4#t=35.416)

Zum Beispiel: Eine Prüfung schlägt fehl, diese Karte setzt den Status auf Rejected mit ausgeschaltetem Trigger workflows, sodass nichts erneut startet.

</details>

## Einstellungen

### Status

Der Status, den das Dokument erhält. Sie können wählen:

| Status | Bedeutung |
| --- | --- |
| **Error** | Das Dokument ist als fehlerhaft markiert. |
| **Rejected** | Das Dokument ist abgelehnt. |
| **Ready for validation** | Das Dokument wartet darauf, dass ein Benutzer es in der Validierung prüft. |
| **Pending Approval** | Das Dokument wartet auf die Freigabe. |
| **Pending second approval** | Das Dokument wartet auf die zweite Freigabe. |
| **Archived** | Das Dokument wird ins Archiv verschoben. Wird es wiederhergestellt, erhält es seinen vorherigen Status zurück. |
| **Finished** | Die Verarbeitung des Dokuments ist abgeschlossen. |
| **Exported** | Das Dokument wurde exportiert, bleibt aber offen, zum Beispiel damit es noch zur Freigabe zurückgesendet werden kann. |

Das Setzen eines Status führt den dahinterstehenden Schritt nicht aus. **Pending second approval** bedeutet zum Beispiel nicht, dass jemand die erste Freigabe erteilt hat.

### Trigger Workflows (nur Version 3)

Entscheidet, ob die Statusänderung Workflows starten darf.

* **false:** Durch diese Statusänderung wird kein Workflow gestartet. Verwenden Sie dies, sofern nicht ein anderer Workflow das Dokument im neuen Status weiterbearbeiten soll.
* **true:** DocBits startet die Workflows, deren Bedingungen auf das Dokument im neuen Status passen. Sie starten, nachdem der aktuelle Workflow abgeschlossen ist. Die Karte wartet nicht auf sie und zeigt nicht an, ob sie erfolgreich waren; siehe die Workflow logs.

Wählen Sie immer einen Wert. Stellen Sie bei **true** sicher, dass der Workflow, der diese Karte enthält, selbst nicht auf den neuen Status passt, sonst läuft er ein zweites Mal. Siehe [Status ändern, ohne den Workflow neu zu starten](../../../workflow-learning-path/status-and-reentry.md).

## Kartenversionen

| Version | Einstellungen | Startet Workflows nach der Änderung |
| --- | --- | --- |
| **1** | Status | Ja, immer |
| **2** | Status | Ja, immer |
| **3** | Status, Trigger Workflows | Nur bei **Trigger Workflows** = **true** |

Die Versionen 1 und 2 funktionieren gleich. Version 3 ergänzt **Trigger Workflows**, sodass Sie entscheiden können, ob der neue Status andere Workflows startet. Verwenden Sie Version 3 für neue Workflows. Wenn Sie eine vorhandene Karte von Version 3 auf eine ältere Version zurückschalten, gilt **Trigger Workflows** nicht mehr und jede Statusänderung kann wieder Workflows starten.

## Gut zu wissen

* **Gleicher Status, keine Wirkung.** Hat das Dokument den gewählten Status bereits, ändert sich nichts und es startet kein Workflow.
* **Archived startet nie Workflows**, in keiner Version.
* **Webhooks sind nicht betroffen.** Webhooks für Statusänderungen werden gesendet, unabhängig davon, was Sie für **Trigger Workflows** wählen.
* **Eine Änderung kann abgelehnt werden.** Wenn Ihre Organisation abgeschlossene Dokumente sperrt, kann ein **Finished**-Dokument nur auf **Archived** oder **Error** gesetzt werden. Jede andere Änderung wird abgelehnt, der Status bleibt wie er war, und der Workflow log zeigt einen Fehler.
* **Tests simulieren nur.** In einem Card Test oder Advanced Test im workflow designer sehen die folgenden Karten den neuen Status, aber der Status wird nicht gespeichert und es wird kein Workflow gestartet.

## Beispiel

**Ziel:** eine Rechnung nach den Prüfungen zur Freigabe senden.

1. Bedingungen: **Document type** ist _Invoice_ und **Document status** **Is** **Ready for validation**.
2. **Change Status to** (Version 3): **Status** = **Pending Approval**, **Trigger Workflows** = **false**.

**Ergebnis:** Die Rechnung wechselt zu **Pending Approval** und wartet auf die Freigabe. Durch die Änderung wird kein anderer Workflow gestartet, und dieser Workflow läuft nicht erneut, weil das Dokument nicht mehr **Ready for validation** ist.
