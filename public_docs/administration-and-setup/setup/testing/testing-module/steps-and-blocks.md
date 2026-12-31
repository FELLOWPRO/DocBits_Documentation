# Schritte und fertige Bausteine

Diese Seite erklärt, wie man eine Vorlage im Editor aufbaut ([Vorlagen](templates.md)): die Schrittgruppen, die
erweiterten Einstellungen eines Schritts, die fertigen Bausteine und wie ein Test Werte von einem Schritt zum nächsten weitergibt.

## Schritt hinzufügen

Im Vorlageneditor **+ Schritt hinzufügen** auswählen. Das Menü **Was soll als Nächstes passieren?** listet die Schritte auf. Die fünf
einfachen Schritte sind **Seite öffnen**, **Klicken**, **Etwas eingeben**, **Warten, bis etwas sichtbar ist** und **Prüfen**.
Vier **Gruppen** enthalten die spezielleren Schritte. Eine Gruppe auswählen, um ihre Schritte zu sehen:

| Gruppe | Schritte |
|---|---|
| **Tabelle** | **Tabellenzeile prüfen**, **Tabellenzeile anklicken**, **Anzahl prüfen**. Für Listen wie die Dokumentliste im Dashboard. |
| **Seite** | **Seitenadresse prüfen**, **Seite neu laden** (siehe [Neu laden und fortsetzen](reload-and-resume.md)), **Mauszeiger auf Element**. |
| **Dokument** | **Auf Dokumentstatus warten**: wartet, bis ein Dokument einen Status erreicht, zum Beispiel *Bereit zur Validierung*. |
| **Werte** | **Wert merken**: behält einen Text von der Seite für spätere Schritte. |

**Fertige Bausteine** fügen mehrere Schritte auf einmal hinzu (siehe unten). **Mehr …** bietet weitere Schritte: eine Option auswählen, eine Datei hochladen, eine Taste drücken,
einen Schalter umlegen und einen Screenshot aufnehmen (Screenshot-Schritte werden vom In-Browser-Runner übersprungen).

<figure><img src="../../../../.gitbook/assets/testing-22-step-groups-de.png" alt="Menü Schritt hinzufügen mit geöffneter Gruppe Seite"><figcaption><p>In der Gruppe „Seite“ können Sie die Seitenadresse prüfen, die Seite neu laden oder den Mauszeiger auf ein Element bewegen.</p></figcaption></figure>

Um einen Schritt auf ein Element der Seite zu richten, es in der Liste auswählen oder **Pick in app** verwenden
([Ein Element in der App auswählen](pick-in-app.md)).

## Advanced-Einstellungen eines Schritts

Jeder Schritt hat eine **Erweitert**-Zeile. Auswählen, um die Einstellungen dieses Schritts zu öffnen. Die zugeklappte Zeile zeigt, was
geändert wurde, zum Beispiel *Erweitert · 120 s* oder *Erweitert · Aufräumen*.

| Einstellung | Bedeutung |
|---|---|
| **Zeitlimit (Sekunden)** | Wie lange der Schritt dauern darf, bis zu 120 Sekunden. Leer lassen für den Standard von 30 Sekunden. Schritte, die auf ein Dokument warten, haben ihr eigenes, längeres Limit. |
| **Wiederholungen** | Wie oft DocBits den Schritt wiederholt, wenn er fehlschlägt (0 bis 3). |
| **Optionaler Schritt (Fehler lässt den Test nicht scheitern)** | Wenn der Schritt fehlschlägt, zeigt das Protokoll ihn mit seinem Fehler als übersprungen an, und der Test läuft weiter. |
| **Continue on failure** | Nur bei Prüfschritten: Der Test läuft nach einer fehlgeschlagenen Prüfung weiter und schlägt am Ende fehl. Anders als bei einem optionalen Schritt bleibt der Fehler als Abweichung des Laufs sichtbar. |
| **Abschnitt** | **Vorbereitung**, **Prüfung** oder **Aufräumen**. **Prüfung** ist der Standard. |

Vorbereitungsschritte richten den Test ein. Prüfschritte sind der Test selbst. Aufräumschritte entfernen, was der Test hinterlassen
hat, zum Beispiel ein Dokument, das er hochgeladen hat. **Schritte im Abschnitt Aufräumen laufen auch, wenn der Test fehlgeschlagen ist** oder ein Timeout hatte, und
ein fehlgeschlagener Aufräumschritt ändert nie das Ergebnis des Tests. Sie müssen die letzten Schritte der Vorlage sein; der Editor meldet einen Fehler, wenn ein
normaler Schritt nach einem Aufräumschritt folgt. Sie laufen nicht, wenn Sie den Test stoppen oder den Tab schließen.
Eine Vorlage mit Aufräumschritten wird als Schema 1.3 gespeichert (siehe [Für Entwickler](for-developers.md)).

<figure><img src="../../../../.gitbook/assets/testing-27-advanced-step-de.png" alt="Erweiterte Einstellungen eines Schritts mit Zeitlimit, Wiederholungen und Abschnitt Aufräumen"><figcaption><p>Schritte im Abschnitt „Aufräumen“ laufen auch dann, wenn der Test fehlschlägt.</p></figcaption></figure>

**Continue on failure** wird nur bei Prüfschritten angeboten, zum Beispiel **Check field**. Damit stoppt eine fehlgeschlagene
Prüfung weder den Test noch die nächste Datei einer Regressionsvorlage: Das Protokoll hält den fehlgeschlagenen Wert fest und
der Test endet als fehlgeschlagen. Ausschalten, wenn eine fehlgeschlagene Prüfung den Test an dieser Stelle stoppen muss.

<figure><img src="../../../../.gitbook/assets/testing-37-advanced-continue.png" alt="Erweiterte Einstellungen zum Warten auf den Dokumentstatus mit 600 Sekunden Zeitlimit"><figcaption><p>Die Option „Continue on failure“ in der englischen Ansicht lässt den Test nach einem Fehler weiterlaufen.</p></figcaption></figure>

## Fertige Bausteine

**+ Schritt hinzufügen** auswählen, dann **Fertige Bausteine**. Ein Baustein fügt die Schritte einer häufigen Abfolge zusammen mit den
Parametern hinzu, die er braucht. Jeder Schritt lässt sich danach ändern.

| Baustein | Was er hinzufügt |
|---|---|
| **Upload a document** | Öffnet das Dashboard, öffnet den Upload-Dialog, wählt die Testdatei aus und bestätigt. |
| **Dokumentfeld prüfen** | Öffnet ein Dokument und vergleicht ein Feld mit einem erwarteten Wert. |
| **Exportstatus prüfen** | Öffnet ein Dokument und vergleicht dessen Status. |
| **Dokument hochladen und warten, bis es verarbeitet ist** | Lädt die Testdatei hoch, merkt sich das neue Dokument und wartet auf dessen Status. |
| **Zeile in Tabelle finden** | Prüft, dass eine Zeile der Dashboard-Liste mit einer bestimmten Rechnungsnummer existiert, und öffnet sie. |
| **Wert merken** | Merkt sich einen Text von der Seite für spätere Schritte. |

<figure><img src="../../../../.gitbook/assets/testing-23-ready-made-blocks-de.png" alt="Menü Fertige Bausteine im Vorlageneditor"><figcaption><p>Ein Baustein fügt mehrere Schritte ein. Damit können Sie zum Beispiel ein Dokument hochladen und auf die Verarbeitung warten.</p></figcaption></figure>

### Upload document and wait until processed

Diesen Baustein verwenden, wenn ein späterer Schritt das Dokument braucht, das der Test gerade hochgeladen hat. Er erkennt das neue Dokument
selbst, nicht an der obersten Zeile der Liste, sodass nie versehentlich ein älteres Dokument gewählt wird. Dann liest er
`document_id` aus **Field value → Validation header**, merkt es sich für die Statusprüfung und wartet, bis das
Dokument den erwarteten Status erreicht (Standard *Bereit zur Validierung*, bis zu 10 Minuten; er stoppt sofort, wenn
das Dokument den Status *Error* erhält).
Er fügt die Eingabewerte **fixture** (die Testdatei) und **expected_status** hinzu und erhöht die Zeit des gesamten Tests auf mindestens 15 Minuten.

<figure><img src="../../../../.gitbook/assets/testing-upload-and-wait-validation-header-20261106.png" alt="Baustein zum Hochladen und Warten mit der Dokument-ID aus der Kopfzeile der Validierung"><figcaption><p>Der Baustein lädt die Datei hoch und wartet auf die Verarbeitung. Die Abbildung zeigt die englische Ansicht.</p></figcaption></figure>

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
**Tabelle**-Gruppe; **Anzahl prüfen** zählt Zeilen oder jedes andere Element.

## Einen Wert merken und später verwenden

Ein Test braucht oft einen Wert, der nur existiert, während er läuft, zum Beispiel die ID eines Dokuments, das er gerade hochgeladen hat.

1. **Wert merken** hinzufügen (Gruppe **Werte**). Quelle des Werts wählen: ein Text der Seite, die Seiten-
   adresse (ein Teil des Pfads oder ein Query-Parameter) oder eine Zelle einer Tabellenzeile. Unter **Merken als** einen Namen eingeben,
   zum Beispiel `document_id`. **Als geheim behandeln (nie angezeigt)** einschalten für Werte, die nirgends auftauchen dürfen.
2. In einem späteren Schritt den gemerkten Wert wählen, statt einen zu tippen. Der Schritt zeigt einen Chip wie
   *document_id · gemerkt*. In der Vorlagen-JSON steht `{{vars.document_id}}`.

Zwei Arten von Werten lassen sich in einem Schritt verwenden:

| Art | Schreibweise | Herkunft | Beispiel |
|---|---|---|---|
| **Input** | `{{params.name}}` | Die gespeicherte [Eingabe](inputs.md): Sie ist für jeden Lauf dieser Eingabe gleich. Mit der Parameter-Schaltfläche neben einem Wert erstellen. | *fixture · changes per run* |
| **Remembered value** | `{{vars.name}}` | Ein früherer **Wert merken**-Schritt desselben Laufs. | *document_id · gemerkt* |

<figure><img src="../../../../.gitbook/assets/testing-25-remember-and-wait-de.png" alt="Zwei Schritte zum Speichern der Dokument-ID und Warten auf den Status Bereit zur Validierung"><figcaption><p>„Wert merken“ speichert die Dokument-ID als document_id. Der nächste Schritt wartet auf den Status dieses Dokuments.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-26-input-value-de.png" alt="Upload-Schritt mit dem Eingabewert fixture für die Testdatei"><figcaption><p>Der Eingabewert fixture bestimmt, welche Testdatei der aktuelle Durchlauf hochlädt.</p></figcaption></figure>

Ein gemerkter Wert existiert nur für den aktuellen Lauf und wird nie in der Vorlage oder im Protokoll gespeichert. Gemerkte
Werte überstehen ein [Neuladen der Seite](reload-and-resume.md) innerhalb des Tests, sofern sie nicht als geheim markiert sind.
