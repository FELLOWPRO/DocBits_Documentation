# Feldwert setzen

<figure><img src="../../../../../.gitbook/assets/workflow_card_action_set_field_to_text_v2-de-de.png" alt="Feldwert setzen, Version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-field-text/v1/de.mp4" %}

**Video:** Karte: Feld auf Text setzen · 0:37 · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-field-text/v1/de.vtt)

<details>

<summary>Transkript</summary>

**Feld auf Text setzen** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-field-text/v1/de.mp4#t=0.25)

Die Karte Feld auf Text setzen schreibt Text in ein Feld des Dokuments. Wählen Sie das Feld, zum Beispiel Anmerkungen, und tippen Sie den Text.

**Der Text ersetzt den alten Wert** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-field-text/v1/de.mp4#t=16.216)

Der Text ersetzt, was vorher im Feld stand, und das Dokument wird damit gespeichert. Kann das Dokument nicht gespeichert werden, nimmt die Karte ihren Fehlerpfad.

**Beispiel: der Grund in Anmerkungen** · [0:26](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-field-text/v1/de.mp4#t=26.183)

Zum Beispiel schreibt die Karte bei fehlgeschlagener Stückpreisprüfung Stückpreis prüfen in Anmerkungen. Der Validierer sieht sofort, warum das Dokument angehalten hat.

</details>

## **Zweck:**

Diese Workflow-Karte ist darauf ausgelegt, ein angegebenes Feld im Dokument automatisch auf einen vordefinierten Textwert zu setzen, basierend auf den in den Abschnitten **„Wenn“** und **„Und“** definierten Bedingungen. Sie ermöglicht es Benutzern, die Dateneingabe zu optimieren, indem sichergestellt wird, dass Felder mit konsistenten Werten befüllt werden, wenn bestimmte Kriterien erfüllt sind.

## **Bestandteile der Karte:**

1. **Feldname**
   * **Beschreibung**: Gibt das Feld an, das mit dem Textwert aktualisiert wird.
   * **Detailliert**: Das ausgewählte Feld wird mit dem angegebenen Textwert aktualisiert, wenn die Bedingungen in den Abschnitten **„Wenn“** und **„Und“** erfüllt sind.
2. **Text**
   * **Beschreibung**: Legt den Textwert fest, der im Zielfeld gesetzt wird, wenn die Bedingungen als erfüllt ausgewertet werden.
   * **Detailliert**: Dies kann eine benutzerdefinierte Nachricht, ein Status oder ein vordefinierter Wert sein, den der Benutzer in das Feld schreiben möchte. Der Text sollte dem erwarteten Eingabeformat des Feldes entsprechen (z. B. alphanumerisch, Datum oder andere Arten textueller Informationen).

## **Funktionalität:**

* **Bedingungsauswertung**: Das System wertet die Bedingungen in den Abschnitten **„Wenn“** und **„Und“** aus:
  * Sind **beide Bedingungen erfüllt**, werden die im **„Dann“-Abschnitt** definierten Aktionen ausgeführt. Konkret wird das Zielfeld (Feldname) mit dem angegebenen Text befüllt.
  * Ist **entweder der "Where"- oder der "And"-Abschnitt nicht erfüllt**, wird keine Aktion ausgeführt, und das Feld bleibt unverändert. Die Aktionen des **„Dann“-Abschnitts** werden vollständig übersprungen, wenn eine der Bedingungen nicht erfüllt ist.
* **Ausführung der Aktion**: Sind beide Bedingungen in den Abschnitten **„Wenn“** und **„Und“** erfüllt, befüllt das System das angegebene Feld automatisch mit dem gewählten Textwert. Sind die Bedingungen nicht erfüllt, werden keine Änderungen am Feld vorgenommen.

## **Einrichtung und Konfiguration:**

Um diese Karte einzurichten:

1. **Wählen Sie das Feld aus** (Feldname), das mit dem Textwert aktualisiert wird. Die verfügbaren Felder im Dokument werden zur Auswahl aufgelistet.
2. **Geben Sie den Textwert an**, der in das Zielfeld geschrieben wird, wenn die Bedingungen erfüllt sind.
3. Die Aktion wird nur ausgeführt, wenn sowohl die Bedingungen im **„Wenn“**- als auch im **„Und“**-Abschnitt als erfüllt ausgewertet werden.

## **Fazit:**

Die Workflow-Karte **„Feld auf Text setzen“** bietet eine unkomplizierte Möglichkeit, das Befüllen von Textwerten in bestimmte Dokumentfelder auf Basis vordefinierter Bedingungen zu automatisieren. Dies reduziert die manuelle Dateneingabe und sorgt für Konsistenz bei der Dokumentverarbeitung, was sie zu einem nützlichen Werkzeug für die Automatisierung von Workflows und die Steigerung der Effizienz macht.

<!-- workflow-card-practical-example-20261021 -->

## Praxisbeispiel

**Wann nutzen:** Ein Dokument mit einer festen Kennzeichnung zur manuellen Prüfung versehen.

**Wo:** Standard-Workflow-Designer → Dann → Dokumentenfeld.

**Konfiguration:** Wählen Sie in Version 2 das vorhandene Textfeld `custom_field_1` und tragen Sie den festen Text `MANUAL_REVIEW` ein.

**Erwartetes Ergebnis und Gegenbeispiel:** Erreicht der Beleg die Aktion und gelingt die Aktualisierung, enthält das Feld `MANUAL_REVIEW`. Eine falsche vorhergehende Bedingung verhindert das Erreichen der Aktion. Die Karte weist keinen Benutzer zu. Prüfen Sie Feldtyp, gespeicherten Wert und mögliche Aktualisierungsfehler.

Die Beispiele beschreiben erwartete Ergebnisse. Verwenden Sie die in Ihrer Organisation tatsächlich konfigurierten Felder und angebotenen Werte.

## Admin-Beispielvideo

Wann ich einen festen Text als Kennzeichnung benötige und wie ich ein vorhandenes Dokumentenfeld dafür auswähle. Die Beispiele zeigen erwartete Ergebnisse.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-set-field-text-admin/v1/de.mp4" %}

[Video mit deutschen Untertiteln öffnen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-set-field-text-admin/v1/de-theme-v4.html)

[Transkript lesen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-set-field-text-admin/v1/de.txt)

**Passende Anleitungen** · [Field is, Docfield is und zwei Felder vergleichen](../../../workflow-learning-path/field-conditions.md) · [Karten verstehen und zuverlässig konfigurieren](../../../workflow-learning-path/card-reference-standard.md)
