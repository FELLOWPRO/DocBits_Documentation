# Vorhandensein und Inhalt eines Dokumentfelds prüfen

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_docfield_status_v1-de-de.png" alt="Vorhandensein und Inhalt eines Dokumentfelds prüfen, Version 1" width="634"><figcaption><p>Version 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_docfield_status_v2-de-de.png" alt="Vorhandensein und Inhalt eines Dokumentfelds prüfen, Version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-docfield-status/v1/de.mp4" %}

**Video:** Karte: Feld leer oder nicht · 0:47 · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-docfield-status/v1/de.vtt)

<details>

<summary>Transkript</summary>

**Feld leer oder nicht** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-docfield-status/v1/de.mp4#t=0.25)

Die Karte Feld ist prüft, ob ein Feld des Dokuments leer ist. Wählen Sie das Feld, zum Beispiel Bestellung, und den Status: Leer oder nicht im Dokument, oder Im Dokument und nicht leer.

**Fehlend zählt als leer** · [0:18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-docfield-status/v1/de.mp4#t=18.716)

Ein Feld gilt als leer, wenn es keinen Wert hat, nur Leerzeichen, ein nicht aktiviertes Kontrollkästchen oder eine leere Liste. Ein Feld, das nicht im Dokument ist, gilt ebenfalls als leer. Passt der Status, ist die Karte wahr. Sonst ist sie falsch.

**Beispiel: keine Bestellung** · [0:37](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-docfield-status/v1/de.mp4#t=37.083)

Zum Beispiel geht eine Rechnung ohne Bestellung an den Freigebenden für Rechnungen ohne Bestellung. Rechnungen mit Bestellung nehmen den anderen Pfad, zum Beispiel den Bestellabgleich.

</details>

## Wann Sie sie nutzen

Prüfen Sie mit dieser Karte, ob ein Dokumentfeld leer oder fehlend ist, zum Beispiel wenn eine Rechnung keine Rechnungsnummer hat und eine zusätzliche Prüfung braucht. Dies ist eine Bedingung; konfigurieren Sie die nachfolgende Aktion separat.

**Wo:** Standard-Workflow → zusätzliche Bedingungen (AND) → Document Field.

## Konfiguration — Version 2

| Einstellung | Beispielwert |
| --- | --- |
| Field | `invoice_id` — Rechnungsnummer |
| Field status | Empty or missing (`field_empty`) |

Wählen Sie ein tatsächlich in Ihrer Organisation konfiguriertes Feld aus. Die Option `field_not_empty` prüft, ob das Feld einen Wert enthält.

<!-- workflow-card-practical-example-20261021 -->

## Praxisbeispiel

| Beispielwert | Erwartetes Ergebnis für `field_empty` |
| --- | --- |
| Leeres oder fehlendes Feld | Bedingung erfüllt |
| `DEMO-001` | Bedingung nicht erfüllt |
| Nummer vorhanden, aber falsch | Bedingung nicht erfüllt — das Feld enthält weiterhin einen Wert |

Dies sind Beispiele für erwartete Ergebnisse. Ergänzen Sie eine passende Inhaltsbedingung, um die Nummer selbst zu prüfen; diese Karte prüft den Feldstatus. In Version 2 werden führende und nachgestellte Leerzeichen aus Text entfernt, bevor geprüft wird, ob das Feld leer ist.

## Admin-Beispielvideo

Das Video zeigt, wo Sie die Karte im Workflow Builder finden und wie sie Dokumente erkennt, bei denen die Rechnungsnummer fehlt. Die Beispiele zeigen erwartete Ergebnisse.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-field-status-admin/v1/de.mp4" %}

[Video mit deutschen Untertiteln öffnen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-field-status-admin/v1/de-theme-v4.html)

[Transkript lesen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-field-status-admin/v1/de.txt)

**Passende Anleitungen** · [Field is, Docfield is und zwei Felder vergleichen](../../../workflow-learning-path/field-conditions.md) · [Karten verstehen und zuverlässig konfigurieren](../../../workflow-learning-path/card-reference-standard.md)
