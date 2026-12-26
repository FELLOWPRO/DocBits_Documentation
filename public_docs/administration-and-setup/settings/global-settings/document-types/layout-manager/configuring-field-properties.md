# Feldeigenschaften konfigurieren

Der **Layout Builder** steuert, wie ein Feld in einem Dokumentlayout erscheint: seine Bezeichnung, seine Breite und sein Verhalten, während jemand ein Dokument bearbeitet. Er ist getrennt von den [Feldeinstellungen](../fields/configuring-field-properties-1.md) des Dokumenttyps, in denen Sie Pflichtwerte, Validierung, OCR und Abgleich konfigurieren.

Der Bereich **Eigenschaften** auf der rechten Seite des Builders ist immer geöffnet und folgt dem, was Sie auswählen. So können Sie das Layout durcharbeiten und ein Feld nach dem anderen anpassen, ohne die Seite zu verlassen.

## Das Feld auswählen, das Sie ändern möchten

1. Gehen Sie zu **Settings → Document Types** und wählen Sie auf der Karte eines Dokumenttyps **Layouts**.
2. Wählen Sie **Edit**, um ein eigenes Layout zu ändern. Mit **View** öffnen Sie ein Systemlayout schreibgeschützt. Der Layout Builder öffnet sich auf dem Tab **Felder**.
3. Wählen Sie das Feld auf der Arbeitsfläche oder eine Zeile im Tab **Struktur** oder **Felder**. Das Feld wird auf der Arbeitsfläche hervorgehoben, und der Bereich **Eigenschaften** zeigt es: die Bezeichnung und direkt unter der Überschrift den technischen Feldnamen mit einem Kopiersymbol.

<figure><img src="../../../../../.gitbook/assets/settings-layout-field-properties-20261208-de.png" alt="Das Feld Rechnungsnummer ist ausgewählt. Rechts zeigt Eigenschaften den technischen Feldnamen und die Bereiche Darstellung, Verhalten, Werte und Listen sowie Automatisierung; im Abschnitt Darstellung steht Element Width in Percentage auf 50 mit den Voreinstellungen 25, 33, 50, 66, 75 und 100."><figcaption><p>Wählen Sie das Feld in der Arbeitsfläche. Der technische Name steht im Bereich Eigenschaften direkt unter der Feldüberschrift.</p></figcaption></figure>

Lesen Sie den technischen Feldnamen, bevor Sie eine Option ändern. Zwei Felder können dieselbe Bezeichnung tragen, zum Beispiel zwei Felder namens **Lieferdatum**, und nur der technische Name unterscheidet sie.

## Die Abschnitte des Bereichs Eigenschaften

Der Bereich gliedert seine Optionen in einklappbare Abschnitte. Es werden nur die Abschnitte angezeigt, die für das ausgewählte Element gelten – ein Textelement hat zum Beispiel keinen Abschnitt **Verhalten**. Wählen Sie eine Abschnittsüberschrift, um ihn zu öffnen oder zu schließen.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-display-en-20261102.png" alt="Bereich Eigenschaften des Feldes Rechnungsnummer mit geöffnetem Abschnitt Darstellung: Label, Field Name, Display Label On Left, Element Width in Percentage mit den Voreinstellungen 25 bis 100 und Is Textarea, sowie geöffneter Abschnitt Verhalten mit Readonly, Hidden und Tab index"><figcaption><p><strong>Darstellung</strong> und <strong>Verhalten</strong> des ausgewählten Feldes.</p></figcaption></figure>

| Abschnitt | Optionen | Was er ändert |
| --- | --- | --- |
| **Darstellung** | **Label**, **Field Name**, **Display Label On Left**, **Element Width in Percentage**, **Is Textarea** | Den für das Feld angezeigten Text, den Namen, unter dem die App es speichert, die Position der Bezeichnung, die Breite innerhalb der Zeile und ob die Eingabe mehrere Zeilen umfasst. |
| **Verhalten** | **Schreibgeschützt**, **Versteckt**, **Tab-Index** | Ob das Feld bearbeitet werden kann, ob es in diesem Layout ausgeblendet ist und seine Position, wenn jemand mit der Tab-Taste durch das Formular wechselt. |
| **Werte & Listen** | **Select AI modeltype**, **Select list of values**, **Field length**, **Banned keywords** | Welches KI-Modell und welche Werteliste das Feld verwenden darf, die maximale Zeichenzahl und die Wörter, die das Feld nicht akzeptieren darf. |
| **Automatisierung** | **Run workflow on change**, **Run script on Change** | Startet einen Workflow oder ein Skript, sobald sich der Wert des Feldes ändert. Konfigurieren Sie den Workflow oder das Skript zuerst. |

**Element Width in Percentage** nimmt eine Zahl; die Voreinstellungen **25**, **33**, **50**, **66**, **75** und **100** daneben setzen sie mit einem Klick. Ein Feld mit **50** füllt die Hälfte seiner Zeile; zwei Felder mit **50** passen nebeneinander.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-values-automation-en-20261102.png" alt="Bereich Eigenschaften, gescrollt zu den Abschnitten Verhalten, Werte & Listen und Automatisierung: Readonly, Hidden und Tab index, dann Select AI modeltype, Select list of values, Field length und Banned keywords, dann Run workflow on change und Run script on Change"><figcaption><p><strong>Werte & Listen</strong> und <strong>Automatisierung</strong> für dasselbe Feld.</p></figcaption></figure>

**Banned keywords** akzeptiert eine kommagetrennte Liste, zum Beispiel `_, *`. **Field length** begrenzt, wie viele Zeichen das Feld annimmt.

### Optionen, die vom Element abhängen

Einige Optionen erscheinen nur für bestimmte Elemente:

| Element | Option | Was sie bewirkt |
| --- | --- | --- |
| Feld mit eingeschaltetem **Display Label On Left** | **Label Width in Percentage** | Anteil der Zeile, den die Bezeichnung einnimmt, von 3 bis 100. |
| Textfeld | **Enforce list of values** (nachdem Sie eine Werteliste gewählt haben) | Es werden nur Werte aus der gewählten Liste akzeptiert. |
| Check Box | **Field group**, **Field threshold** | Gruppe und Schwellenwert, zu denen die Check Box gehört. |
| Button | **Select Button Type** | Was der Button tut. Buttons in Genehmigungslayouts haben zusätzlich **Select Button Appearance**. |
| Button Save and go back to Dashboard | **Enforce validation** | Validiert das Dokument, bevor der Button es speichert. |
| Horizontal Separator | **Color**, **Size** | Farbe und Stärke (1 bis 10) der Linie. |
| Extracted Tables | **Column Header Prefix** | Text, der den Spaltenüberschriften vorangestellt wird. |
| Gruppe | **Is Sticky Group**, **Is Hidden Group**, Gruppen-Tastenkürzel | Eine Sticky-Gruppe wird als fixierter Bereich der Validierungsmaske markiert. Eine ausgeblendete Gruppe wird weggelassen, siehe unten. Mit dem Tastenkürzel legen Sie eine Tastenkombination für die Gruppe fest; ist sie bereits vergeben, meldet der Builder das, und **Shift+K** zeigt die vorhandenen Tastenkürzel. |
| Gruppe | **Borders & spacing**: **Active Right Border**, **Active Bottom Border** | Welche Rahmen der Gruppe gezeichnet werden. |
| Horizontal Separator | **Borders & spacing**: **Space From Top**, **Space From Bottom** | Der Abstand über und unter der Linie. |
| Table Of Checkboxes, Extracted Table | Abschnitt **Table** | Einstellungen der ausgewählten Tabelle, Zeile oder Spalte. |
| Button | **Translation Key** | Übersetzung der Bezeichnung, siehe [Layout Builder](../../../../setup/document-types/layout-builder.md). |

Ist ein Feld in den [Feldeinstellungen](../fields/configuring-field-properties-1.md) als ausgeblendet markiert, sehen Benutzer es nicht, auch wenn es Teil des Layouts ist; der Bereich **Eigenschaften** weist darauf hin und bietet einen Button **Make visible** an.

## Eine Gruppe ausblenden

Eine ganze Gruppe, zum Beispiel **Details der Rechnung**, lässt sich in der Validierungsmaske ausblenden. Wählen Sie die Gruppe auf der Arbeitsfläche oder im Tab **Struktur** und schalten Sie im Bereich **Eigenschaften** **Is Hidden Group** ein. Neue Gruppen sind zunächst sichtbar.

Eine ausgeblendete Gruppe wird nur in der Validierungsmaske weggelassen. Ihre Felder behalten ihre Werte und werden weiterhin validiert und exportiert.

Um eine Gruppe je Dokument aus- oder einzublenden, verwenden Sie die Skriptfunktion [`set_group_is_hidden()`](../script/scripting-in-docbits/field-functions.md#set_group_is_hidden). Eine Skripteinstellung überschreibt den Schalter für dieses Dokument: Ein Skript kann eine Gruppe anzeigen, die das Layout ausblendet, oder eine Gruppe ausblenden, die das Layout anzeigt.

## Die Änderung speichern

Jede Änderung wird sofort auf der Arbeitsfläche angezeigt und bleibt ungespeichert, bis Sie in der Kopfzeile des Builders **Speichern** wählen. Die weiteren Aktionen der Kopfzeile, einschließlich Vorlagenerzeugung und Standardvorlagen, beschreibt [Änderungen speichern und anwenden](save-and-apply-changes.md).

Validierung, OCR, Abgleich und Pflichtwerte gehören nicht zu diesem Bereich. Konfigurieren Sie sie in den Feldeinstellungen des Dokumenttyps, beschrieben unter [Feldeigenschaften konfigurieren](../fields/configuring-field-properties-1.md). Einen Rundgang durch den ganzen Bildschirm bietet [Im Layout Builder navigieren](navigating-the-layout-manager.md).

Technische Feldnamen und konfigurierte Origin-Namen werden nicht automatisch übersetzt. Speichern Sie nur beabsichtigte Änderungen und testen Sie die resultierende Validierungsmaske mit repräsentativen Dokumenten. Zu den Schwellenwerten für Validierung und Erkennung des Dokumenttyps siehe [Validierung und Match Score festlegen](../fields/setting-validation-and-match-score.md).
