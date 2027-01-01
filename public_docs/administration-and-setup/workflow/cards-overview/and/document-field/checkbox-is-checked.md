# Das Kontrollkästchen ist aktiviert

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_checkbox_is_v2.png" alt="Workflow card Document Field: Checkbox Field Name is checked: Boolean, version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-checkbox/v1/de.mp4" %}

**Video:** Karte: Checkbox is checked · 0:37 · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-checkbox/v1/de.vtt)

<details>

<summary>Transkript</summary>

**Checkbox is checked** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-checkbox/v1/de.mp4#t=0.25)

Die Karte Checkbox prüft ein Kontrollkästchen-Feld des Dokuments. Wählen Sie das Feld, zum Beispiel Special handling, und ob es aktiviert sein soll oder nicht.

**Leer bedeutet nicht aktiviert** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-checkbox/v1/de.mp4#t=16.583)

Ein leeres Kontrollkästchen gilt als nicht aktiviert. Hat das Dokument kein solches Kontrollkästchen, nimmt die Karte ihren Fehlerausgang.

**Beispiel: ein Haken für Special handling** · [0:25](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-checkbox/v1/de.mp4#t=25.983)

Zum Beispiel setzt der Prüfer einen Haken bei Special handling, und der Workflow sendet das Dokument an das Logistikteam. Dokumente ohne Haken nehmen den normalen Weg.

</details>

## Zweck:

Diese Workflow-Karte prüft, ob ein Kontrollkästchen-Feld am Dokument aktiviert oder nicht aktiviert ist. Sie kann verwendet werden, um einen Workflow erst dann weiterlaufen zu lassen, wenn eine Markierung am Dokument gesetzt wurde, zum Beispiel eine Prüfmarkierung.

## Bestandteile der Karte:

1. **Field Name**
   * **Beschreibung:** Der technische Name des Kontrollkästchen-Felds am Dokument.
   * **Detail:** Das Feld sollte ein Kontrollkästchen-Feld (Boolean) des Dokumenttyps sein.
2. **Boolean**
   * **Beschreibung:** Der Zustand, den das Kontrollkästchen haben soll.
   * **Optionen:**
     * **True:** Das Kontrollkästchen soll aktiviert sein.
     * **False:** Das Kontrollkästchen soll nicht aktiviert sein.

## Funktionsweise:

* **Bedingungsauswertung:** Wenn der Workflow die Karte erreicht, liest sie den aktuellen Wert des Felds am Dokument und vergleicht ihn mit **Boolean**. Die Karte beobachtet das Feld nicht über die Zeit hinweg und ändert es nicht.
  * Ein leerer Wert eines Kontrollkästchens gilt als nicht aktiviert.
  * Ist kein **Boolean**-Wert ausgewählt, prüft die Karte auf ein nicht aktiviertes Kontrollkästchen.
  * Ist das Feld kein Kontrollkästchen-Feld, vermerkt die Karte dies im Workflow log und vergleicht dennoch seinen Wert.
* **Aktionsausführung:**
  * **True Condition:**\
    Wenn der Zustand des Kontrollkästchens **Boolean** entspricht, läuft der Workflow mit den nächsten Karten weiter.
  * **False Condition:**\
    Wenn er nicht entspricht, endet der Workflow mit einer nicht erfüllten Bedingung.
* **Fehlende Daten:** Existiert das Feld am Dokument nicht, wertet die Karte die Bedingung nicht aus. Sie meldet, dass das Feld am Dokument nicht gefunden wurde, was sich von einem nicht aktivierten Kontrollkästchen unterscheidet.

## Einrichtung und Konfiguration:

* Die Karte kann als And-Bedingung aus der Kategorie **Document Field** hinzugefügt werden. Dann wird der technische Name des Kontrollkästchen-Felds in **Field Name** eingegeben und **True** oder **False** ausgewählt.
* **Test Card** im Kartenmenü des Workflow Builder kann verwendet werden, um die Konfiguration an einem Dokument mit aktiviertem Kontrollkästchen, einem mit nicht aktiviertem und einem ohne das Feld zu prüfen.

## Fazit:

Die Workflow-Karte „Checkbox is checked“ macht ein Kontrollkästchen am Dokument zu einer Workflow-Bedingung. So kann ein Workflow auf einen manuellen Schritt warten, etwa eine abgeschlossene Prüfung, bevor die folgenden Aktionen ausgeführt werden.

**Weiterführende Anleitungen** · [Choose Field is, Docfield is or Compare two Fields](../../../workflow-learning-path/field-conditions.md) · [Understand and configure workflow cards](../../../workflow-learning-path/card-reference-standard.md)
