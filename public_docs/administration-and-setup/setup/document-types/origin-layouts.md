# Herkunftsabhängige Layouts

{% embed url="https://youtu.be/-m45XGiIeig" %}
DocBits-Herkunftseinstellung: länderspezifische Standards für Datums- und Zahlenformate
{% endembed %}

{% hint style="info" %}
Diese Seite beschreibt den herkunftsbasierten Builder. Er wird für Dokumenttypen verwendet, bei denen **Layouts verwalten** ausgeschaltet ist: Der Link **Layouts** auf der Karte des Dokumenttyps öffnet **Layouts & Selection Rules**, und die Layouts öffnen sich in diesem Builder mit einer Herkunftsauswahl oben links. Ist **Layouts verwalten** eingeschaltet, wählen Auswahlregeln das Layout, und die Herkunft ist nur eine Bedingung unter vielen; siehe [Layout-Auswahlregeln](../../settings/global-settings/document-types/layout-manager/layout-selection-rules.md).
{% endhint %}

DocBits passt Dokumentlayouts hervorragend an ihre geografische Herkunft an und standardisiert gleichzeitig Elemente wie Währungsformate anhand der Browser-Einstellungen des Benutzers. Sehen wir uns an, wie Sie mit dem Layout Builder Layouts für unterschiedliche Herkunftsländer anpassen können, zum Beispiel für die USA und Deutschland.

<figure><img src="../../../.gitbook/assets/s150-origin_layout_1-de.png" alt="Layout-Builder mit deutschen Bedienelementen."><figcaption><p>Layout-Builder mit deutschen Bedienelementen.</p></figcaption></figure>

## **Herkunftsbasierte Anpassung verstehen**

* Standardisierung von Währung und Format: Unabhängig von der Währung oder dem Format des Originaldokuments wandelt DocBits diese Elemente auf dem Server entsprechend den Browser-Einstellungen des Benutzers in ein standardisiertes ISO-Format um.
* Geografische Layout-Anpassung: Das System ermöglicht es, Dokumentlayouts anhand ihrer geografischen Herkunft anzupassen. Sie können also für Dokumente aus verschiedenen Ländern jeweils eigene Felder und Formate festlegen.

## **Beispiel: Layouts für die USA und Deutschland**

* US-Layout: Für eine US-Rechnung können Sie Felder für die City Tax aufnehmen, passend zur üblichen Steuerstruktur in den USA.
* Deutschland-Layout: Ein deutsches Rechnungslayout kann das Feld für die City Tax dagegen weglassen, da diese in Deutschland keine übliche Abgabe ist.

## **Den Layout Builder verwenden**

* Origin Layout auswählen: Wählen Sie im Layout Builder die Herkunft in der Auswahl oben links. Damit wird das Layout dieser Herkunft geladen; gibt es noch keines, legt DocBits es an. Haben Sie ungespeicherte Änderungen, fragt DocBits zuerst nach.
* Felder anpassen: Passen Sie das Layout an, indem Sie Felder hinzufügen oder entfernen. Nehmen Sie zum Beispiel für ein US-Layout das Feld „City Tax“ auf.
* Anwenden und testen: Wenden Sie das angepasste Layout auf Ihre Dokumente an und testen Sie es, um die Korrektheit sicherzustellen.

<figure><img src="../../../.gitbook/assets/origin_layout_2.svg" alt=""><figcaption></figcaption></figure>

## **Tipps für eine wirkungsvolle Anpassung**

* Regionale Unterschiede verstehen: Machen Sie sich mit den steuerlichen und formatbezogenen Besonderheiten der einzelnen Regionen vertraut.
* Regelmäßige Aktualisierung: Aktualisieren Sie Ihre Layouts regelmäßig, damit sie Änderungen regionaler Vorschriften widerspiegeln.
* Feedback der Benutzer: Nutzen Sie das Feedback von Benutzern in unterschiedlichen Regionen, um Layouts weiter zu verfeinern.

## Standardlayout auf mehrere Herkunftsländer anwenden

Wenn Sie das Standardlayout auf mehrere Herkunftsländer anwenden möchten, wählen Sie in der Kopfzeile des Builders das Symbol **Standardlayout auf die Herkunft anwenden**.

<figure><img src="../../../.gitbook/assets/s150-origin_layout_3-de.png" alt="Herkunftsauswahl im Layout-Builder; Herkunftscodes bleiben unverändert."><figcaption><p>Herkunftsauswahl im Layout-Builder; Herkunftscodes bleiben unverändert.</p></figcaption></figure>

Es öffnet sich ein Popup, in dem Sie die Herkunftsländer auswählen können, auf die das Standardlayout angewendet werden soll. Mit **Alle auswählen** beziehungsweise durch Aufheben der Auswahl können Sie Ihre Auswahl schnell anpassen. Das Popup zeigt die Anzahl der aktuell ausgewählten Herkunftsländer an.

<figure><img src="../../../.gitbook/assets/s150-origin_layout_4-de.png" alt="Dialog zum Anwenden eines Standardlayouts auf ausgewählte Herkünfte."><figcaption><p>Dialog zum Anwenden eines Standardlayouts auf ausgewählte Herkünfte.</p></figcaption></figure>

Klicken Sie nach der Auswahl auf **Anwenden auf … Herkünfte**. Eine Erfolgsmeldung bestätigt, dass die Herkunftsländer aktualisiert wurden.
