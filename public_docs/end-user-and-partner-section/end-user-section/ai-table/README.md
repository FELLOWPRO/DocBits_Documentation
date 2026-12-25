# AI Table

Mit AI Table prüfen Sie extrahierte Positionen, korrigieren Spalten und speichern passende Anweisungen für ein Lieferantenlayout. Wählen Sie unten die Anleitung für Ihre Aufgabe. Structured Output hat eine eigene Konfigurationsanleitung mit Standard/Ja/Nein, Überschreibungen, der Vorschau und einem durchgängigen Beispiel.

* [Einstellungen und Überschreibungen](configuration.md)
* [Structured Output für Tabellen](structured-output.md)
* [Spalten und Korrekturen](columns-and-corrections.md)
* [KI-Anweisungen](ai-instructions.md)
* [AI-Tabellen-Tags](ai-table-tags.md)
* [Extraktion erklären und Fehler eingrenzen](explain-extraction.md)
* [Assistent und Berechtigungen](assistant-and-permissions.md)
* [Videos](videos.md)

<figure><img src="../../../.gitbook/assets/anatomy-ai-table.svg" alt="Isometrische Darstellung eines Tabellenlesers: Ein Lesekopf mit einer Anweisungskassette tastet eine Dokumenttabelle ab, ein Patchfeld steckt jede zurückgegebene Spalte in eine konfigurierte Spalte, und die konfigurierten Spalten stehen als Behälter mit je einem Drehschalter für Use AI mit drei Stellungen da."><figcaption><p>Die KI liest die Tabelle und liefert Spalten zurück. Jede zurückgegebene Spalte wird einer konfigurierten Tabellenspalte zugeordnet (eine zurückgegebene Spalte ohne Zuordnung bleibt ausgeblendet), jede konfigurierte Spalte hat ihre eigene Einstellung „KI nutzen“ (Standard, Ja oder Nein), und die KI-Anweisungen sowie <strong>Als Training speichern</strong> bestimmen, wie die nächsten Dokumente desselben Lieferantenlayouts gelesen werden.</p></figcaption></figure>

## Wann Sie die AI Table erhalten

* Ein Administrator hat **AI-Tabellen-Extraktion** eingeschaltet (Einstellungen → Verarbeitung von Dokumenten → Klassifizierung und Extraktion, siehe [Einstellungen für Administratoren](.#settings-for-admins)). Ist sie ausgeschaltet, zeigt der Tabellenbereich _Hier wird die KI-Tabelle angezeigt. Aktivieren in …_.
* Prüfen Sie lesbaren Text beziehungsweise die gewählte Vision-Eingabe. Gespeicherte klassische Tabellenregeln können weiterhin den wirksamen Tabellenpfad bestimmen; prüfen Sie [welcher Extraktionspfad tatsächlich verwendet wurde](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md).
* Einzelne Spalten haben ihre eigene dreistufige Auswahl „KI nutzen“. Prüfen Sie neben dieser Auswahl auch die wirksame Quelle und die für das Layout gespeicherten Regeln; das Aktivieren von Structured Output ersetzt nicht jede regelbasierte Tabelle.

Welche KI-Stufe die Tabelle liest (Fast, Full, Nexus), wird pro Organisation festgelegt und kann pro Layout überschrieben werden, siehe [Lieferantenspezifisches KI-Modell](../validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md).

## Die AI Table im Überblick

<figure><img src="../../../.gitbook/assets/ai-table-overview-de.png" alt="KI Extrahierte Tabelle mit ihren Spaltenüberschriften und vier Zeilen"><figcaption><p>Die zwei Reiter, die KI Extrahierte Tabelle und ihre Spaltenüberschriften.</p></figcaption></figure>

* **Reiter.** _KI Extrahierte Tabelle_ zeigt, was die KI gelesen hat. _Extrahierte Tabelle_ ist die klassische Tabelle aus trainierten Regeln. Der KI-Reiter öffnet sich standardmäßig, wenn das Dokument eine AI Table hat.
* **Spaltenüberschrift.** Jede Spalte zeigt ihren Namen, ein kleines **Herkunft**-Symbol (beim Darüberfahren zeigen _KI · Zuordnung_, _KI · Synonym_ und so weiter, wie die KI die Spalte zugeordnet hat), ein **Drei-Punkte-Menü** und, bei einer zugeordneten Spalte, eine **Namensschaltfläche**, mit der Sie ändern können, um welche Spalte es sich handelt.
* **Zeilenschaltflächen.** Das **x** am Zeilenanfang entfernt die Zeile. Ein Rechtsklick auf eine Zeile öffnet _Als Zusatzkosten auswählen_ / _Als zusätzliche Kosten entfernen_.
* **Symbolleiste im Fußbereich.** Die Symbole am unteren Bildschirmrand fügen Spalten und Zeilen hinzu oder blenden sie aus, siehe [Symbolleiste im Fußbereich](columns-and-corrections.md#symbolleiste-im-fussbereich).
* **KI-Anweisungskarte** unter der Tabelle: Prompt, zusätzliche Spalten, **Änderung testen**, **Anwenden**, **Als Training speichern**, **Löschen**, **Exportieren**, siehe [KI-Anweisungen geben](.#give-the-ai-instructions).

{% hint style="info" %}
Die Spaltenfunktionen arbeiten nur, wenn Sie das Dokument bearbeiten können. Sind sie ausgegraut, ist das Dokument schreibgeschützt oder in einer anderen Sitzung gesperrt. Meldet das rote Banner, dass das Dokument von Ihrem eigenen Benutzer in einer anderen Sitzung gesperrt ist, übernimmt **freischalten** die Sperre.
{% endhint %}

## AI Table erneut extrahieren <a id="re-extract-the-ai-table"></a>

Es gibt keine einzelne Schaltfläche für einen neuen KI-Lauf. Was passiert, hängt davon ab, was Sie ändern:

| Sie möchten | Verwenden Sie | Was passiert |
| --- | --- | --- |
| Die Tabelle von der KI anders lesen lassen | **Prompt für die KI** oder **Zusätzliche Spalten für die KI**, dann **Anwenden** | Die KI liest die Tabelle dieses Dokuments erneut. |
| Spaltenzuordnung, ausgeblendete Spalten oder **Extract From** ändern | Die Spaltenfunktionen | DocBits baut die Tabelle aus dem gespeicherten KI-Ergebnis neu auf. Kein neuer KI-Lauf. |
| Das Ergebnis zuerst sehen | **Änderung testen** (erscheint nach einer Änderung) | Zeigt einen Vergleich. Es wird nichts geschrieben. |
| Ohne die gespeicherten Regeln extrahieren | **Löschen** in der Karte mit den KI-Anweisungen | Löscht die gespeicherten Tabellenregeln dieses Layouts, auch für die nächsten Dokumente, und extrahiert die Tabelle erneut. |
| Ein anderes KI-Modell, strukturierte Extraktion oder E-Text verwenden | **Mehr Optionen** (nur Administratoren) | Speichert die Einstellung für dieses Layout und startet das Dokument neu. |
| Das ganze Dokument erneut verarbeiten | [Dokument neu starten](../dashboard/row-actions.md) | Liest alle Felder und die Tabelle erneut, mit den aktuellen Einstellungen und dem gespeicherten Training. |

{% hint style="info" %}
**Anwenden** startet keinen neuen KI-Lauf, wenn Prompt und zusätzliche Spalten unverändert sind. Auch nach **Löschen** oder einem Neustart kann DocBits eine gespeicherte KI-Antwort zu diesem Dokument wiederverwenden, wenn Inhalt, Anweisungen und Einstellungen gleich sind. Die Tabelle kann dann genauso aussehen wie vorher.
{% endhint %}

Schritte: [AI Table Schritt für Schritt erneut extrahieren](ai-instructions.md#re-extract-the-ai-table-step-by-step).


## Einstellungen für Administratoren<a id="settings-for-admins"></a>

Hier weiterlesen: [Einstellungen und Überschreibungen](configuration.md).

### KI nutzen pro Spalte

Hier weiterlesen: [Structured Output für Tabellen](structured-output.md).

<a id="pick-the-right-column-remap"></a>
<a id="the-three-dots-menu"></a>
<a id="footer-toolbar"></a>

## Eine Spalte ändern

Hier weiterlesen: [Spalten und Korrekturen](columns-and-corrections.md).

<a id="suggest-with-nexus"></a>
<a id="test-apply-save-what-each-button-does"></a>

## KI-Anweisungen geben<a id="give-the-ai-instructions"></a>

Hier weiterlesen: [KI-Anweisungen](ai-instructions.md).


## Sehen, was die KI getan hat

Hier weiterlesen: [Extraktion erklären und Fehler eingrenzen](explain-extraction.md).


## Praktische Beispiele

Hier weiterlesen: [Extraktion erklären und Fehler eingrenzen](explain-extraction.md).

<a id="suggest-a-rule-to-your-admin"></a>

## Der Assistant und die AI Table

Hier weiterlesen: [Assistent und Berechtigungen](assistant-and-permissions.md).


## Wer darf was

Hier weiterlesen: [Assistent und Berechtigungen](assistant-and-permissions.md).

<a id="1-read-the-ai-table"></a>
<a id="2-fix-a-column-and-teach-docbits"></a>
<a id="3-three-typical-problems"></a>
<a id="4-discount-tax-and-zero-quantity-lines"></a>
<a id="5-what-the-ai-already-reads-correctly"></a>
<a id="6-the-assistant-and-who-can-change-what"></a>

## Videoserie

Hier weiterlesen: [Videos](videos.md).


## Administrator-Video: eine Spalte ändern

Hier weiterlesen: [Videos](videos.md).

## Verwandte Seiten

* [AI-Tabellen-Tags und Anweisungen](ai-table-tags.md)
* [Positionsfelder und Tabellen trainieren](../../../administration-and-setup/setup/document-training/training-line-fields-table-training)
* [Lieferantenspezifisches KI-Modell](../validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md)
* [Welcher Extraktionspfad wurde verwendet?](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md)
* [Touchless Intelligence](../../../administration-and-setup/analytics-dashboard/touchless-intelligence)
