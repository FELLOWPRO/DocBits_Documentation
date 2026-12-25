# KI-Anweisungen

[AI Table](README.md) · [Structured Output für Tabellen](structured-output.md)

## KI-Anweisungen geben

Unter der Tabelle sagt die Karte **Anweisungen für die KI**, was die KI anders machen soll. Sie hat zwei Eingabefelder und vier Schaltflächen, die Sie ständig benutzen.

<figure><img src="../../../.gitbook/assets/ai-table-instructions-de.png" alt="Karte Anweisungen für die KI mit Prompt, zusätzlichen Spalten und Schaltflächen"><figcaption><p>Die Karte Anweisungen für die KI.</p></figcaption></figure>

* **Prompt für die KI.** Schreiben Sie eine Anweisung pro Zeile, in einfacher Sprache. Tippen Sie **@**, um einen Spaltennamen einzufügen, damit die KI genau weiß, welche Spalte Sie meinen.
* **Zusätzliche Spalten für die KI.** Wählen Sie Spalten, die die KI zusätzlich zu den üblichen liefern muss.
* **Trainingsstatus.** Der Chip zeigt **Training angewendet**, wenn im letzten Lauf ein gespeichertes Training verwendet wurde, andernfalls **Kein Training angewendet**.

<figure><img src="../../../.gitbook/assets/ai-table-prompt-mention-de.png" alt="Die Eingabe von @ öffnet die Liste der Tabellenspalten"><figcaption><p>Tippen Sie im Prompt <strong>@</strong>, um eine Spalte zu wählen. Sobald sich etwas geändert hat, erscheint <strong>Änderung testen</strong> neben <strong>Anwenden</strong>.</p></figcaption></figure>

{% hint style="warning" %}
Ein geänderter Prompt lässt die KI die Tabelle erneut lesen, und das kann jede Spalte verändern, nicht nur die, an die Sie gedacht haben. Prüfen Sie anschließend die gesamte Tabelle.
{% endhint %}

### Mit Nexus vorschlagen

Sie wissen nicht, was Sie schreiben sollen? Klicken Sie auf **Mit Nexus vorschlagen**. DocBits sieht sich die Extraktion dieses Dokuments an und schlägt Anweisungen oder zusätzliche Spalten vor. Nichts wird angewendet, bis Sie auf **Einfügen** (fügt die Zeile Ihrem Prompt hinzu) oder **Spalte hinzufügen** klicken.

<figure><img src="../../../.gitbook/assets/ai-table-nexus-suggest-de.png" alt="Ein Nexus-Vorschlag mit der Schaltfläche Einfügen"><figcaption><p>Ein Vorschlag von Nexus. <strong>Einfügen</strong> kopiert ihn in den Prompt.</p></figcaption></figure>

Hat Ihre Organisation den KI-Berater ausgeschaltet, teilt DocBits Ihnen das mit, statt Vorschläge zu machen.

### Testen, anwenden, speichern: was jede Schaltfläche bewirkt

| Schaltfläche | Was passiert | Für die nächsten Dokumente gespeichert? |
| --- | --- | --- |
| **Änderung testen** | Führt Ihre Änderung aus und zeigt einen Vergleich. **Es wird nichts geschrieben**, weder in das Dokument noch als Regel. | Nein |
| **Anwenden** | Baut die Tabelle mit Ihren Änderungen neu auf und übernimmt das Ergebnis in dieses Dokument im Editor. Die KI liest die Tabelle nur dann erneut, wenn sich der Prompt oder die zusätzlichen Spalten geändert haben; sonst verwendet DocBits das gespeicherte KI-Ergebnis. Dauerhaft wird das Ergebnis erst, wenn Sie das Dokument speichern. | Nein |
| **Als Training speichern** (Tooltip *Regeln speichern*) | Speichert Prompt, zusätzliche Spalten, Spaltenzuordnung, ausgeblendete Spalten, Betragsformate und **Extract From**-Einstellungen für dieses Lieferantenlayout. Die nächsten Dokumente dieses Layouts werden auf dieselbe Weise gelesen. | Ja |
| **Löschen** (Tooltip *Regeln löschen*) | Löscht die gespeicherten Tabellenregeln dieses Lieferantenlayouts ohne zusätzliche Bestätigung und extrahiert die Tabelle erneut ohne sie. Entfernt auch klassisches Tabellentraining, das für dasselbe Layout gespeichert wurde. Speichern Sie das Dokument, um die neue Tabelle zu behalten. | Entfernt sie |
| **Exportieren** | Lädt die Tabelle als CSV-Datei herunter. | Nein |

{% hint style="info" %}
Überschriften-Zuordnungen, **Spalte löschen**, **Betragsformatierung**, **Extract From** und **Tabellenspalte wiederherstellen** verhalten sich wie **Anwenden**: Sie bauen die Tabelle für dieses Dokument sofort neu auf und werden mit dem Dokument gespeichert, nicht als Regel. Nur **Als Training speichern** bringt DocBits etwas für die nächsten Dokumente bei.
{% endhint %}

Hat das Dokument bereits Zeilen, die einer Bestellung zugeordnet sind, warnen Anwenden und Speichern, dass **Bestellzuordnungen verloren gehen können**. Wählen Sie **Fertig**, um fortzufahren, und gleichen Sie anschließend erneut ab.

<figure><img src="../../../.gitbook/assets/ai-table-test-change-de.png" alt="Dialog Änderung testen mit vier geänderten Zellen in der Spalte DESCRIPTION"><figcaption><p>Der Dialog <strong>Änderung testen</strong> vergleicht das neue Ergebnis mit der Tabelle, die Sie gerade sehen. Hier hat eine Anweisung die vier Beschreibungen in Großbuchstaben geändert.</p></figcaption></figure>

Der Dialog **Änderung testen** zählt, was sich ändern würde: geänderte Zellen, hinzugefügte Spalten, fehlende Spalten und neu zugeordnete Spalten. Jede Zelle ist als **Hinzugefügt**, **Geändert**, **Fehlend**, **Neu zugeordnet** oder **Unverändert** markiert. Unten listet der Dialog die Nachweise für den Lauf auf: *Wirksame Hinweise*, *Ausgewähltes Training*, *Spaltenrichtlinie* und *Überschreibungen aus der Anfrage verwendet*. Wählen Sie **Ergebnis auf dieses Dokument anwenden**, um es zu übernehmen (speichern Sie dann das Dokument), oder **Verwerfen**, um es zu verwerfen. Ändern Sie den Prompt nach dem Testen, gilt das Ergebnis als veraltet, und Sie müssen erneut testen.

Nach **Als Training speichern** meldet DocBits, dass das Training bei der nächsten Neuverarbeitung verwendet wird; der aktuelle Lauf hat es noch nicht verwendet. Prüfen Sie beim nächsten Dokument mit diesem Layout, dass der Chip **Training angewendet** anzeigt.

### AI Table Schritt für Schritt erneut extrahieren <a id="re-extract-the-ai-table-step-by-step"></a>

1. Öffnen Sie das Dokument im Validierungsbildschirm und wählen Sie den Tab **KI Extrahierte Tabelle**. Das Dokument muss bearbeitbar sein.
2. Ändern Sie unter der Tabelle **Prompt für die KI** oder **Zusätzliche Spalten für die KI**. Ohne eine Änderung an dieser Stelle liest die KI die Tabelle nicht erneut.
3. Wählen Sie **Änderung testen**, um zuerst zu vergleichen, und dann **Ergebnis auf dieses Dokument anwenden**. Oder wählen Sie direkt **Anwenden**.
4. Ist das Dokument einer Bestellung zugeordnet, erscheint eine Warnung. **Fertig** fährt fort und entfernt die Zuordnungen; gleichen Sie die Zeilen danach erneut ab.
5. Prüfen Sie die ganze Tabelle und speichern Sie dann das Dokument. Ohne Speichern geht die neue Tabelle verloren.
6. Sollen die nächsten Dokumente dieses Layouts genauso gelesen werden, wählen Sie **Als Training speichern**.

Weitere Wege, die Tabelle erneut zu extrahieren, zum Beispiel nach einem Wechsel des KI-Modells: [AI Table erneut extrahieren](README.md#re-extract-the-ai-table).
