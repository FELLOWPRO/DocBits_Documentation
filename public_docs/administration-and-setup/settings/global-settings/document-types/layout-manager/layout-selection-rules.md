# Layout-Auswahlregeln

## Überblick

Ein **Layout** legt fest, welche Felder und Gruppen ein Benutzer auf den Bildschirmen **Validierung**, **Genehmigung**, **Ablehnung** und **Prüfung** eines Dokuments sieht – und in welcher Reihenfolge. Layouts gestalten Sie im [Layout-Manager](./).

Klassisch wählte DocBits das Layout anhand der **Herkunft** des Dokuments: dem Land bzw. der Region aus den Spracheinstellungen des Dokuments, etwa `DE` oder `US`. Jede Herkunft hatte ihre eigene Kopie des Layouts, und nichts anderes konnte die Auswahl beeinflussen.

Mit **Layout-Auswahlregeln** werden Layouts zu wiederverwendbaren Bausteinen, die von der Herkunft unabhängig sind, und **Regeln** entscheiden, welches Layout ein Dokument erhält:

> *Wenn* das Dokument eine Bedingung erfüllt, *dann* erhält es dieses Layout. Die Regeln werden von oben nach unten geprüft; **die erste passende Regel gewinnt**. Passt keine Regel, wird das **Standardlayout** verwendet.

Die Herkunft steht weiterhin zur Verfügung – als eine Bedingung unter vielen. Eine Regel kann genauso gut den Lieferanten, den Betrag, den Dokumentstatus, die Extraktionsmethode oder ein beliebiges Kopffeld auswerten.

### Probleme, die sie lösen

| Anforderung | Klassische herkunftsbasierte Layouts | Mit Auswahlregeln |
| --- | --- | --- |
| Die Rechnungen eines Lieferanten brauchen zusätzliche Felder (Projekt, Zollnummer) | ohne neue Herkunft nicht möglich | Regel *Supplier ID is 10020* → Layout „Rechnung mit Projektfeldern“ |
| DE-, AT- und CH-Dokumente sollen gleich aussehen | drei Kopien desselben Layouts, die gepflegt werden müssen | ein Layout, eine Regel pro Herkunft (oder eine ANY-Gruppe), die darauf verweist |
| E-Rechnungen brauchen einen einfacheren Bildschirm als gescannte PDFs | nicht möglich | Regel *Extraction Method is ELECTRONIC\_DOCUMENT_ → Layout „E-Rechnung“ |
| Rechnungen mit hohem Wert brauchen mehr Felder auf dem Genehmigungsbildschirm | nicht möglich | Approval-Regel *Total Amount greater than 10000* → Layout „Genehmigung hoher Beträge“ |
| Der zweite Genehmiger soll einen anderen Bildschirm sehen als der erste | eigener Layouttyp „zweite Genehmigung“ | Approval-Regel *Document Status is Pending second approval* → Layout „Zweite Genehmigung“ |

## Regelbasierte Layouts aktivieren

Regelbasierte Layouts werden **pro Dokumenttyp** von einem **Organisationsadministrator** eingeschaltet.

1. Gehen Sie zu **Settings → Document Processing → Document Types**.
2. Klicken Sie auf der Karte des Dokumenttyps auf das **Settings**-Symbol (Zahnrad).
3. Öffnen Sie **Manage Layouts** und schalten Sie den Schalter ein.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/lsr-manage-layouts-toggle-en-20261102.png" alt="Der Abschnitt Manage Layouts in den zusätzlichen Einstellungen eines Dokumenttyps, mit dem Untertitel Enable Layout Management und dem eingeschalteten Schalter Manage Layouts."><figcaption><p><em>Abbildung · Englisch</em> — Der Schalter Manage Layouts in den zusätzlichen Einstellungen eines Dokumenttyps</p></figcaption></figure>
<!-- English source image: lsr-manage-layouts-toggle-en-20261102.png -->

Der Link **Layouts** auf der Karte des Dokumenttyps öffnet immer **Layouts & Selection Rules**. Der Schalter ändert, wie das Layout gewählt wird und wie es sich öffnet: Mit eingeschaltetem **Manage Layouts** wählen [Auswahlregeln](#so-wird-ein-layout-ausgewahlt) das Layout, und die Layouts öffnen sich im regelbasierten Builder; ist der Schalter aus, zeigt die Seite nur die Layouts, sie öffnen sich im herkunftsbasierten Builder ([Origin-Layouts](../../../../setup/document-types/origin-layouts.md)), und die Origin des Dokuments wählt das Layout. Der Tab **Selection rules** bleibt in beiden Fällen sichtbar.

### Was beim Einschalten passiert

DocBits wandelt Ihre vorhandenen herkunftsbasierten Layouts einmalig in Regeln um – für diesen Dokumenttyp und für jeden Bildschirm:

* Das Layout der Herkunft **DEFAULT** wird zum **Standardlayout** (dem Fallback).
* Jedes Layout einer bestimmten Herkunft wird zu einer Regel **„Layout for XX“** mit der Bedingung *Document Origin is XX*, die auf dieses Layout verweist. Diese Regeln erhalten Prioritäten in Schritten von 10 (zum Beispiel 2000, 2010, 2020 …), sodass Sie eigene Regeln davor, dazwischen oder danach einordnen können.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/lsr-default-layout-row-en-20261102.png" alt="Das Ende der Liste der Auswahlregeln: die letzten Herkunftsregeln Layout for UY und Layout for VN, gefolgt von der FALLBACK-Zeile Default layout mit der Markierung is_default, die verwendet wird, wenn keine Regel darüber passt."><figcaption><p><em>Abbildung · Englisch</em> — Die bei der Aktivierung erzeugten Herkunftsregeln, gefolgt vom Standardlayout (FALLBACK)</p></figcaption></figure>
<!-- English source image: lsr-default-layout-row-en-20261102.png -->

Es wird nichts gelöscht oder an den Layouts selbst geändert. Unmittelbar nach der Aktivierung erhält daher jedes Dokument genau das Layout, das es auch vorher erhalten hat. Erst wenn Sie Regeln hinzufügen oder ändern, ändert sich das Verhalten.

**Beim Ausschalten** kehrt der Dokumenttyp sofort zur herkunftsbasierten Auswahl zurück. Die Regeln bleiben erhalten, werden aber nicht verwendet, und sie wirken wieder, sobald Sie den Schalter erneut einschalten. Nur ein Organisationsadministrator kann den Schalter umlegen.

## Der Bildschirm „Layouts & Selection Rules“

<figure><img src="../../../../../.gitbook/assets/settings-layout-rules-20261208-de.png" alt="Layout- und Auswahlregeln für Rechnungen mit den Reitern Layouts und Auswahlregeln, den Bildschirmtypen Feldvalidierung, Genehmigung, Ablehnen und Rezension sowie der Schaltfläche Neues Layout"><figcaption><p>Im Reiter Layouts verwalten Sie die Layouts je Bildschirmtyp. Über Auswahlregeln bestimmen Sie, wann ein Layout verwendet wird.</p></figcaption></figure>

* **Layouts / Selection rules** (in der Kopfzeile der Seite) wechseln zwischen der Liste der Layouts und der Liste der Regeln. Die Zahlen zeigen, wie viele es jeweils gibt.
* **Field Validation / Approval / Reject / Review** wechseln den **Bildschirm**. Jeder Bildschirm hat eigene Layouts, eigene Regeln und ein eigenes Standardlayout – eine Approval-Regel ändert niemals den Validierungsbildschirm.
* Auf dem Tab **Layouts** können Sie Layouts erstellen, bearbeiten, klonen und löschen. Jede Karte zeigt, ob eine Regel das Layout verwendet („Not targeted by rules“, wenn keine es tut). Filtern Sie mit **All / My layouts / System**; Systemlayouts werden mit DocBits ausgeliefert und können angezeigt und geklont, aber nicht geändert oder gelöscht werden. Als Name eines Klons wird der Layoutname gefolgt von **(Clone)** vorgeschlagen, bei vergebenem Namen mit einer Nummer. Ein Layout, auf das noch eine Regel verweist, lässt sich nicht löschen.

{% hint style="info" %}
Erste und zweite Genehmigung teilen sich die Layouts und Regeln von **Approval**. Damit die zweite Genehmigungsstufe einen eigenen Bildschirm erhält, fügen Sie eine Approval-Regel mit der Bedingung *Document Status is Pending second approval* hinzu – siehe das [Beispiel](layout-selection-rules.md#different-screens-for-first-and-second-approval).
{% endhint %}

## So wird ein Layout ausgewählt

Jedes Mal, wenn ein Dokument geöffnet wird, und erneut nach dem Speichern, bestimmt DocBits dessen Layout für den aktuellen Bildschirm:

1. Die **aktiven Regeln** des Bildschirms werden in der Reihenfolge ihrer **Priorität** geprüft (niedrigste Zahl zuerst). **Die erste Regel, deren Bedingung zutrifft, gewinnt**, und ihr Layout wird verwendet.
2. Passt keine Regel, wird das **Standardlayout** verwendet.
3. Gibt es auch kein Standardlayout, greift DocBits auf die klassische herkunftsbasierte Auswahl zurück.

Regeln, deren Layout gelöscht wurde oder leer ist, werden übersprungen.

### Ein durchgerechnetes Beispiel

Regeln des Bildschirms **Field Validation**:

| Priorität | Regel | Bedingung | Layout |
| --- | --- | --- | --- |
| 5 | Project invoices | *Supplier ID is 10020* | Rechnung mit Projektfeldern |
| 10 | E-Rechnungen | *Extraction Method is ELECTRONIC\_DOCUMENT_ | E-Rechnung |
| 2020 | Layout for DE | *Document Origin is DE* | Field Validation Layout (DE) |
| — | Standardlayout | — | Field Validation Layout (Base) |

Welches Layout jedes Dokument erhält:

| Dokument | Lieferant | Extraktion | Herkunft | Layout | Begründung |
| --- | --- | --- | --- | --- | --- |
| 1 | 10020 | E-Rechnung | DE | Rechnung mit Projektfeldern | Priorität 5 passt zuerst; spätere Regeln werden nicht geprüft |
| 2 | 10040 | E-Rechnung | DE | E-Rechnung | Priorität 5 passt nicht, 10 schon |
| 3 | 10040 | gescanntes PDF | DE | Field Validation Layout (DE) | nur die Herkunftsregel passt |
| 4 | 10040 | gescanntes PDF | US | Field Validation Layout (Base) | keine Regel passt → Standardlayout |

**Die Reihenfolge ist entscheidend**: Platzieren Sie spezifische Regeln (ein Lieferant) oberhalb allgemeiner Regeln (ein Land).

### Wenn ein Benutzer ein Feld ändert, das die Regeln auswerten

Das Layout wird immer anhand der **aktuellen** Werte des Dokuments gewählt. Korrigiert ein Benutzer auf dem Validierungsbildschirm zum Beispiel den Lieferanten, wählt DocBits das Layout nach dem Speichern erneut, und der Bildschirm kann zu einem anderen Layout wechseln. Es gehen keine Daten verloren: Ein Feld, das nicht Teil des neuen Layouts ist, behält seinen Wert; es wird nur nicht angezeigt, bis wieder ein Layout gilt, das es enthält.

## Auswahlregeln verwalten

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/lsr-rules-list-en-20261102.png" alt="Der Tab Selection rules des Bildschirms Field Validation: eine Tabelle mit den Spalten Priority, Rule and conditions, Target layout, Source und Active, die erste Zeile mit der Markierung FIRST, Ziehgriffe links und ein Drei-Punkte-Menü in jeder Zeile."><figcaption><p><em>Abbildung · Englisch</em> — Der Tab Selection rules des Bildschirms Field Validation</p></figcaption></figure>
<!-- English source image: lsr-rules-list-en-20261102.png -->

Jede Zeile zeigt die **Priorität** (die erste Zeile ist mit **FIRST** markiert), den **Regelnamen und -schlüssel** mit den zugehörigen **Bedingungen**, das **Ziellayout**, das Badge **Source** und einen Schalter **Active**.

| Aufgabe | Vorgehen |
| --- | --- |
| Eine Regel erstellen | **New rule** |
| Eine Regel bearbeiten | Auf die Zeile klicken |
| Die Reihenfolge ändern | Den Griff links in der Zeile nach oben oder unten ziehen. Die neue Reihenfolge wird sofort gespeichert. |
| Eine Regel ausschalten | Schalter **Active**. Inaktive Regeln werden ignoriert. |
| Das Ziellayout bearbeiten | **Edit layout** in der Zeile oder im Menü **⋮** |
| Duplizieren, exportieren oder löschen | Menü **⋮** der Zeile (Systemregeln lassen sich nicht exportieren) |
| Regeln exportieren oder importieren | **Export** und **Import** über der Tabelle, siehe unten |
| Eine Regel suchen | **Search rules…** |

Das Badge **Source** zeigt, woher eine Regel stammt: **System**-Regeln werden mit DocBits ausgeliefert. Wenn Sie eine bearbeiten, wird eine Kopie für Ihre Organisation erstellt und als **Customized** angezeigt; das Original bleibt unverändert und kann wiederhergestellt werden. Von Ihnen erstellte Regeln sind **Custom**.

### Regeln exportieren und importieren

**Export** lässt Sie die zu exportierenden Regeln auswählen und lädt sie als JSON-Datei herunter, die nach dem Dokumenttyp benannt ist (zum Beispiel `layout_selection_rules_INVOICE_20261111.json`). Systemregeln werden nicht angeboten. **Import** liest eine solche Datei, zum Beispiel um Regeln in eine andere Organisation oder Umgebung zu übernehmen, und zeigt eine Vorschau mit den Regeln, die importiert, übersprungen würden oder fehlschlagen, bevor etwas geschrieben wird. Existiert bereits eine Regel mit demselben Namen, wählen Sie, wie damit umgegangen wird: **skip** (Standard) oder Import unter einem neuen Namen. Öffnen Sie nach einem Import jede neue Regel und prüfen Sie, ob ihr Ziellayout das beabsichtigte Layout ist.

### Das Standardlayout

Die letzte Zeile, markiert mit **FALLBACK** und **is\_default**, ist das Standardlayout: Es wird verwendet, wenn keine der Regeln darüber passt, und hat keine Bedingung. Es wird beim Einschalten der Funktion erstellt (aus dem Layout der Herkunft DEFAULT).

{% hint style="info" %}
Um ein anderes Fallback-Layout zu verwenden, erstellen Sie eine Regel **ohne jede Bedingung** und geben ihr die höchste Prioritätsnummer, sodass sie zuletzt geprüft wird. Sie passt auf jedes Dokument, das keine frühere Regel getroffen hat, noch bevor das Standardlayout erreicht wird.
{% endhint %}

## Eine Regel erstellen

Klicken Sie auf dem Tab Selection rules des Bildschirms, den Sie ändern möchten, auf **New rule**.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/lsr-rule-editor-en-20261104.png" alt="Der Editor für Layout-Auswahlregeln einer Rechnung: der zusammenfassende Satz oben, dann Step 1 Scope and priority mit Rule name, Rule key, Document Type, Layout Type, Priority und einem Kontrollkästchen Log execution, Step 2 Applies when mit der Bedingung Document Origin is AR und den Schaltflächen Add Condition und Add nested group, Step 3 Target layout mit dem gewählten Field Validation Layout (AR), und rechts das Live-Vorschau-Panel mit Sample document, matched_by, Resolved layout, Priority hit und watched_fields."><figcaption><p><em>Abbildung · Englisch</em> — Der Regeleditor: Geltungsbereich und Priorität, die Bedingungen, das Ziellayout und die Live-Vorschau dessen, was die Regel bewirken würde.</p></figcaption></figure>
<!-- English source image: lsr-rule-editor-en-20261104.png -->

Der Satz oben fasst die Regel zusammen, während Sie sie aufbauen: „When doc.doc_origin = AR, an INVOICE document gets the origin-ar layout for Field validation. Checked at priority 0 — the first matching rule wins.“

### Schritt 1 – Geltungsbereich & Priorität

| Einstellung | Wirkung |
| --- | --- |
| **Rule Name** | Wird in der Regelliste angezeigt. Beschreiben Sie den Geschäftsfall: „Project invoices“, „E-Rechnungen“, „Genehmigung hoher Beträge“. |
| **Rule key** | Wird aus dem Namen erzeugt und bleibt gleich, wenn Sie die Regel umbenennen. |
| **Document Type** / **Layout type** | Der Dokumenttyp und der Bildschirm, für den die Regel gilt. Wird von der Stelle übernommen, an der Sie **New rule** angeklickt haben. |
| **Priority** | Niedrigere Zahlen werden zuerst geprüft. Lassen Sie Lücken (5, 10, 20 …), damit Sie später Regeln einfügen können. |
| **Log execution** | Zeichnet jede Auswertung der Regel auf, damit Sie später nachvollziehen können, warum ein Dokument gepasst hat oder nicht. Lassen Sie es aus, bis Sie diese Spur brauchen. Siehe [Regelausführungsprotokolle](../rule-execution-logs.md). |

### Schritt 2 – Applies when

Die Bedingung, die ein Dokument erfüllen muss. Sie können verwenden:

* **Dokumentattribute**: Document Origin, Extraction Method, Document Status, Sub Document Type,
* **Kopffelder**: Supplier ID, Total Amount, Currency, Purchase Order und jedes weitere Feld des Dokumenttyps,
* einen **benutzerdefinierten JSON-Pfad** (Advanced).

Tabellenspalten sind nicht verfügbar: Das Layout wird einmal für das gesamte Dokument gewählt.

Lassen Sie den Schritt leer, damit die Regel bei dieser Priorität auf jedes Dokument passt. Wie Bedingungen funktionieren – ALL / ANY, verschachtelte Gruppen, alle Operatoren, leere Werte, Groß-/Kleinschreibung – wird unter [Regelbedingungen (Applies when)](../rule-conditions-applies-when.md) erklärt.

### Schritt 3 – Ziellayout

Klicken Sie auf das Layout, das das Dokument erhalten soll. Die Liste zeigt Ihre eigenen Layouts und die Systemlayouts des ausgewählten Bildschirms. Ein Layout kann nicht gelöscht werden, solange eine Regel darauf verweist.

### Live-Vorschau

Der Bereich rechts zeigt, was die Regel für ein Beispieldokument bewirkt, das die Werte Ihrer Bedingungen hat:

| Zeile | Bedeutung |
| --- | --- |
| **Sample document** | Die für die Vorschau verwendeten Werte, entnommen aus Ihren Bedingungen |
| **matched\_by** | Ob eine Regel gepasst hat (`rule`) oder das Standardlayout verwendet wird |
| **Resolved layout** | Das Layout, das das Beispieldokument erhalten würde |
| **Priority hit** | Die Priorität der Regel, die gepasst hat |
| **watched\_fields** | Die Felder, von denen die Layoutauswahl abhängt. Ändert ein Benutzer eines davon, wird das Layout erneut gewählt. |

Klicken Sie auf **Create Rule** (beim Bearbeiten auf **Save rule**), um zu speichern. **Cancel** führt zurück zur Regelliste.

## Beispiele

### Zusätzliche Felder für einen Lieferanten

Bildschirm **Field Validation** · Priorität **5** · *Supplier ID is 10020* · Ziel *Rechnung mit Projektfeldern* (ein Klon Ihres Standardlayouts mit den zusätzlichen Feldern für Projekt und Kostenstelle).

### Ein Layout für mehrere Länder

Bildschirm **Field Validation** · Priorität **100** · **ANY of**: *Document Origin is Deutsch*, *Document Origin is Austria*, *Document Origin is Switzerland* · Ziel *DACH-Rechnung*. Deaktivieren Sie die migrierten Regeln „Layout for AT“ und „Layout for CH“, falls sie auf ältere Kopien verweisen.

### Ein einfacherer Bildschirm für E-Rechnungen

Bildschirm **Field Validation** · Priorität **10** · *Extraction Method is ELECTRONIC\_DOCUMENT_ · Ziel *E-Rechnung* (ohne OCR-bezogene Felder).

### Ein strengerer Genehmigungsbildschirm für hohe Beträge

Bildschirm **Approval** · Priorität **10** · *Total Amount greater than 10000* · Ziel *Genehmigung hoher Beträge* (mit Kostenstelle, Budgetverantwortlichem und Vertragsnummer).

### Unterschiedliche Bildschirme für erste und zweite Genehmigung

Bildschirm **Approval** · Priorität **5** · *Document Status is Pending second approval* · Ziel *Second Approval Layout*. Dokumente in der ersten Genehmigungsstufe passen nicht und erhalten das Standardlayout von Approval.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/lsr-rule-editor-approval-en-20261104.png" alt="Eine Approval-Auswahlregel im Editor: Regelname Layout for DE, Priorität 2000, die Bedingungen Document Status is Pending second approval und Document Origin is Deutsch, das Ziellayout Second Approval Layout (DE), und die Live-Vorschau mit Beispieldokument, matched_by rule, aufgelöstem Layout und Priority hit 2000."><figcaption><p><em>Abbildung · Englisch</em> — Eine Approval-Regel für die zweite Genehmigungsstufe – die Live-Vorschau rechts zeigt bereits, dass diese Regel bei Priorität 2000 gewinnt.</p></figcaption></figure>
<!-- English source image: lsr-rule-editor-approval-en-20261104.png -->

### Ein spezieller Ablehnungsbildschirm für bestimmte Lieferanten

Bildschirm **Reject** · Priorität **10** · *Supplier ID is one of* `10040, 10041` · Ziel *Ablehnung mit Grundcodes*.

## Bewährte Vorgehensweisen

* **Spezifisch vor allgemein.** Lieferantenregeln oberhalb von Länderregeln, Länderregeln oberhalb des Standardlayouts.
* **Lassen Sie Prioritätslücken** (5, 10, 20 …), damit neue Regeln ohne Neunummerierung hineinpassen.
* **Stützen Sie Bedingungen auf verlässliche Felder.** Lieferant und Herkunft werden früh gesetzt und ändern sich selten. Bedingungen auf Feldern, die Benutzer häufig bearbeiten, lassen den Bildschirm während der Arbeit das Layout wechseln.
* **Klonen Sie, statt bei null anzufangen.** Klonen Sie Ihr Standardlayout und passen Sie es an, damit alle Layouts dieselbe Grundstruktur behalten.
* **Prüfen Sie die Live-Vorschau** und öffnen Sie nach Regeländerungen ein echtes Dokument jeder Art.
* **Behalten Sie für jeden Bildschirm ein sinnvolles Standardlayout**, damit kein Dokument ohne Layout bleibt.

## Fehlerbehebung

| Symptom | Was zu prüfen ist |
| --- | --- |
| Ein Dokument erhält das falsche Layout | Eine frühere Regel passt zuerst. Sehen Sie sich die Regeln darüber an oder den **Priority hit** in der Vorschau. |
| Das Standardlayout wird verwendet, obwohl eine Regel passen sollte | Ist die Regel **Active**? Passt die Bedingung auf den exakten Wert (Groß-/Kleinschreibung, Leerzeichen)? Befindet sich die Regel auf dem richtigen **Bildschirm**-Tab? |
| Das Layout wechselt, während ein Benutzer arbeitet | Ein Feld in **watched\_fields** wurde geändert. Stützen Sie die Regel auf ein stabileres Feld. |
| Ein Layout kann nicht gelöscht werden | Eine Regel verweist noch darauf. Ändern Sie zuerst das Ziel dieser Regel oder löschen Sie sie. |
| Es wird überhaupt kein Layout angezeigt | Keine Regel hat gepasst, es gibt kein Standardlayout und kein herkunftsbasiertes Layout für diesen Bildschirm. Fügen Sie eine Regel ohne Bedingung als Auffangregel hinzu. |
| Nach der Aktivierung hat sich nichts geändert | Erwartetes Verhalten: Die Aktivierung bildet die bisherige herkunftsbasierte Auswahl nach. Fügen Sie eigene Regeln hinzu. |
| Die zweite Genehmigung zeigt das Layout der ersten Genehmigung | Fügen Sie oberhalb der anderen Approval-Regeln eine Approval-Regel auf *Document Status is Pending second approval* hinzu. |

## Verwandte Seiten

* [Regelbedingungen (Applies when)](../rule-conditions-applies-when.md)
* [Benutzerdefinierte Validierungsregeln](../custom-validation-rules.md)
* [Transformationsregeln](../transformation-rules/)
* [Navigieren im Layout-Manager](navigating-the-layout-manager.md)
