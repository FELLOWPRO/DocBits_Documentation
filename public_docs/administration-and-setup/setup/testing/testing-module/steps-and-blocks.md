# Schritte und fertige Bausteine

Diese Seite erklärt, wie man eine Vorlage im Editor aufbaut ([Vorlagen](templates.md)): die Schrittgruppen, die
**Advanced**-Einstellungen eines Schritts, die fertigen Bausteine und wie ein Test Werte von einem Schritt zum nächsten weitergibt.

## Schritt hinzufügen

Im Vorlageneditor **+ Add step** auswählen. Das Menü **What should happen next?** listet die Schritte auf. Die fünf
einfachen Schritte sind **Open page**, **Click**, **Enter something**, **Wait until something is visible** und **Check**.
Vier **Gruppen** enthalten die spezielleren Schritte. Eine Gruppe auswählen, um ihre Schritte zu sehen:

| Gruppe | Schritte |
|---|---|
| **Table** | **Check table row**, **Click table row**, **Check count**. Für Listen wie die Dokumentliste im Dashboard. |
| **Page** | **Check page address**, **Reload page** (siehe [Neu laden und fortsetzen](reload-and-resume.md)), **Hover over element**. |
| **Document** | **Wait for document status**: wartet, bis ein Dokument einen Status erreicht, zum Beispiel *Ready for validation*. |
| **Values** | **Remember value**: behält einen Text von der Seite für spätere Schritte. |

**Ready-made blocks** fügen mehrere Schritte auf einmal hinzu (siehe unten). **More …** bietet weitere Schritte: eine Option auswählen, eine Datei hochladen, eine Taste drücken,
einen Schalter umlegen und einen Screenshot aufnehmen (Screenshot-Schritte werden vom In-Browser-Runner übersprungen).

<figure><img src="../../../../.gitbook/assets/testing-22-step-groups.png" alt="Add step menu with the groups Table, Page, Document and Values; the group Page is open"><figcaption><p>Add step menu with the groups Table, Page, Document and Values; the group Page is open</p></figcaption></figure>

Um einen Schritt auf ein Element der Seite zu richten, es in der Liste auswählen oder **Pick in app** verwenden
([Ein Element in der App auswählen](pick-in-app.md)).

## Advanced-Einstellungen eines Schritts

Jeder Schritt hat eine **Advanced**-Zeile. Auswählen, um die Einstellungen dieses Schritts zu öffnen. Die zugeklappte Zeile zeigt, was
geändert wurde, zum Beispiel *Advanced · 120 s* oder *Advanced · Cleanup*.

| Einstellung | Bedeutung |
|---|---|
| **Time limit (seconds)** | Wie lange der Schritt dauern darf, bis zu 120 Sekunden. Leer lassen für den Standard von 30 Sekunden. Schritte, die auf ein Dokument warten, haben ihr eigenes, längeres Limit. |
| **Retries** | Wie oft DocBits den Schritt wiederholt, wenn er fehlschlägt (0 bis 3). |
| **Optional step (failure does not fail the test)** | Wenn der Schritt fehlschlägt, zeigt das Protokoll ihn mit seinem Fehler als übersprungen an, und der Test läuft weiter. |
| **Continue on failure** | Nur bei **Check**-Schritten: Der Test läuft nach einer fehlgeschlagenen Prüfung weiter und schlägt am Ende fehl. Anders als bei einem optionalen Schritt bleibt der Fehler als Abweichung des Laufs sichtbar. |
| **Section** | **Prepare**, **Check** oder **Cleanup**. **Check** ist der Standard. |

**Prepare**-Schritte richten den Test ein. **Check**-Schritte sind der Test selbst. **Cleanup**-Schritte entfernen, was der Test hinterlassen
hat, zum Beispiel ein Dokument, das er hochgeladen hat. **Cleanup-Schritte laufen auch, wenn der Test fehlgeschlagen ist** oder ein Timeout hatte, und
ein fehlgeschlagener Cleanup-Schritt ändert nie das Ergebnis des Tests. Sie müssen die letzten Schritte der Vorlage sein; der Editor meldet einen Fehler, wenn ein
normaler Schritt nach einem Cleanup-Schritt folgt. Sie laufen nicht, wenn Sie den Test stoppen oder den Tab schließen.
Eine Vorlage mit Cleanup-Schritten wird als Schema 1.3 gespeichert (siehe [Für Entwickler](for-developers.md)).

<figure><img src="../../../../.gitbook/assets/testing-27-advanced-step.png" alt="Advanced settings of a step: time limit, retries, optional step and section, with Cleanup selected"><figcaption><p>Advanced settings of a step: time limit, retries, optional step and section, with Cleanup selected</p></figcaption></figure>

**Continue on failure** wird nur bei **Check**-Schritten angeboten, zum Beispiel **Check field**. Damit stoppt eine fehlgeschlagene
Prüfung weder den Test noch die nächste Datei einer Regressionsvorlage: Das Protokoll hält den fehlgeschlagenen Wert fest und
der Test endet als fehlgeschlagen. Ausschalten, wenn eine fehlgeschlagene Prüfung den Test an dieser Stelle stoppen muss.

<figure><img src="../../../../.gitbook/assets/testing-37-advanced-continue.png" alt="Advanced settings of a Wait for document status step: time limit 600 seconds, Optional step and Continue on failure, Section Check"><figcaption><p>Advanced settings of a <strong>Wait for document status</strong> step with <strong>Continue on failure</strong>.</p></figcaption></figure>

## Fertige Bausteine

**+ Add step** auswählen, dann **Ready-made blocks**. Ein Baustein fügt die Schritte einer häufigen Abfolge zusammen mit den
Parametern hinzu, die er braucht. Jeder Schritt lässt sich danach ändern.

| Baustein | Was er hinzufügt |
|---|---|
| **Upload a document** | Öffnet das Dashboard, öffnet den Upload-Dialog, wählt die Testdatei aus und bestätigt. |
| **Check a document field** | Öffnet ein Dokument und vergleicht ein Feld mit einem erwarteten Wert. |
| **Check export status** | Öffnet ein Dokument und vergleicht dessen Status. |
| **Upload document and wait until processed** | Lädt die Testdatei hoch, merkt sich das neue Dokument und wartet auf dessen Status. |
| **Find row in table** | Prüft, dass eine Zeile der Dashboard-Liste mit einer bestimmten Rechnungsnummer existiert, und öffnet sie. |
| **Remember value** | Merkt sich einen Text von der Seite für spätere Schritte. |

<figure><img src="../../../../.gitbook/assets/testing-23-ready-made-blocks.png" alt="Ready-made blocks in the Add step menu"><figcaption><p>Ready-made blocks in the Add step menu</p></figcaption></figure>

### Upload document and wait until processed

Diesen Baustein verwenden, wenn ein späterer Schritt das Dokument braucht, das der Test gerade hochgeladen hat. Er erkennt das neue Dokument
selbst, nicht an der obersten Zeile der Liste, sodass nie versehentlich ein älteres Dokument gewählt wird. Dann liest er
`document_id` aus **Field value → Validation header**, merkt es sich für die Statusprüfung und wartet, bis das
Dokument den erwarteten Status erreicht (Standard *Ready for validation*, bis zu 10 Minuten; er stoppt sofort, wenn
das Dokument den Status *Error* erhält).
Er fügt die Eingabewerte **fixture** (die Testdatei) und **expected_status** hinzu und erhöht die Zeit des gesamten Tests auf mindestens 15 Minuten.

<figure><img src="../../../../.gitbook/assets/testing-upload-and-wait-validation-header-20261106.png" alt="Steps of the block Upload document and wait until processed, with document_id read from the validation header"><figcaption><p>Steps of the block Upload document and wait until processed</p></figcaption></figure>

{% hint style="info" %}
**Wohin Uploads gehen:** Wenn Ihre Organisation Unterorganisationen hat und das Dashboard alle anzeigt, fragt der Upload-
Dialog normalerweise, zu welcher Unterorganisation das Dokument gehört. Ein Test kann diese Frage nicht beantworten. Während ein
Test im Tab läuft, geht der Upload an die **erste Unterorganisation, die der Dialog anbietet**, ohne zu fragen.
Außerhalb eines Tests ändert sich nichts. Um in eine bestimmte Unterorganisation hochzuladen, starten Sie den Test aus der
Ansicht dieser Unterorganisation.
{% endhint %}

### Find row in table

Der Baustein prüft, dass die Dashboard-Liste eine Zeile mit der angegebenen Rechnungsnummer hat (der Eingabewert **row_value**)
und öffnet sie. Um nach einer anderen Spalte zu suchen, Spalte und Wert im Schritt ändern. Beide Schritte gehören zur
**Table**-Gruppe; **Check count** zählt Zeilen oder jedes andere Element.

## Einen Wert merken und später verwenden

Ein Test braucht oft einen Wert, der nur existiert, während er läuft, zum Beispiel die ID eines Dokuments, das er gerade hochgeladen hat.

1. **Remember value** hinzufügen (Gruppe **Values**). Quelle des Werts wählen: ein Text der Seite, die Seiten-
   adresse (ein Teil des Pfads oder ein Query-Parameter) oder eine Zelle einer Tabellenzeile. Unter **Remember as** einen Namen eingeben,
   zum Beispiel `document_id`. **Treat as secret (never shown)** einschalten für Werte, die nirgends auftauchen dürfen.
2. In einem späteren Schritt den gemerkten Wert wählen, statt einen zu tippen. Der Schritt zeigt einen Chip wie
   *document_id · remembered*. In der Vorlagen-JSON steht `{{vars.document_id}}`.

Zwei Arten von Werten lassen sich in einem Schritt verwenden:

| Art | Schreibweise | Herkunft | Beispiel |
|---|---|---|---|
| **Input** | `{{params.name}}` | Die gespeicherte [Eingabe](inputs.md): Sie ist für jeden Lauf dieser Eingabe gleich. Mit der Parameter-Schaltfläche neben einem Wert erstellen. | *fixture · changes per run* |
| **Remembered value** | `{{vars.name}}` | Ein früherer **Remember value**-Schritt desselben Laufs. | *document_id · remembered* |

<figure><img src="../../../../.gitbook/assets/testing-25-remember-and-wait.png" alt="Remember value stores the document ID; the next step waits for that document"><figcaption><p>Remember value stores the document ID; the next step waits for that document</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-26-input-value.png" alt="A step that uses the input value fixture"><figcaption><p>A step that uses the input value fixture</p></figcaption></figure>

Ein gemerkter Wert existiert nur für den aktuellen Lauf und wird nie in der Vorlage oder im Protokoll gespeichert. Gemerkte
Werte überstehen ein [Neuladen der Seite](reload-and-resume.md) innerhalb des Tests, sofern sie nicht als geheim markiert sind.
