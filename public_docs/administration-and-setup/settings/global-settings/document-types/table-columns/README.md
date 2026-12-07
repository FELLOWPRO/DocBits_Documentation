# Tabellenspalten

Tabellenspalten legen fest, welche Spalten die Positionstabelle eines Dokumenttyps hat: was DocBits in jede Spalte extrahiert, was der Benutzer in der Validierungsmaske sieht und was beim Export an das ERP gesendet wird.

**Wo:** Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Karte des Dokumenttyps → Link **Tabellen** (die Seite heißt *Table columns*). Nur Administratoren können sie öffnen. Diese Seite konfiguriert die Spalten der Positionstabelle, nicht die Spalten des Dashboards.

<figure><img src="../../../../../.gitbook/assets/structured-output-column-choice-de-20261104.png" alt="Die Liste Table columns eines Dokumenttyps mit der Auswahl Use AI einer Spalte"><figcaption><p>Die Liste Table columns. Die Auswahl Use AI einer Spalte bietet Standard, Ja und Nein.</p></figcaption></figure>

## Was Sie sehen

Jede Zeile ist eine Spalte einer Tabelle. Die Liste zeigt:

| Spalte | Bedeutung |
|---|---|
| **Column name** | Technischer Name, aus dem Titel erzeugt (Großbuchstaben, Unterstriche). Wird in Skripten, Export-Mappings und der API verwendet. Kann später nicht geändert werden. |
| **Title** | Bezeichnung, die in der Validierungsmaske angezeigt wird. Klicken Sie auf den Titel, um ihn direkt zu bearbeiten, oder verwenden Sie das Übersetzungs-Symbol in der Spalte *Actions* (*Update translation key*). |
| **Column Type** | Amount, STRING, Date, Number oder BOOLEAN. Bestimmt Validierung und Formatierung. |
| **Table name** | Die Tabelle, zu der die Spalte gehört, zum Beispiel `INVOICE_TABLE`. |
| **Is Required** | Das Dokument kann nicht freigegeben werden, solange diese Spalte in einer beliebigen Zeile leer ist. |
| **Read Only** | Benutzer sehen den Wert, können ihn aber nicht bearbeiten. |
| **Hidden** | Die Spalte wird weder angezeigt noch exportiert. Damit schalten Sie Standardspalten ab, die Sie nicht benötigen. |
| **Use AI** | Dreistufige KI-Auswahl: Standard übernimmt die KI-Vorgabe des Dokumenttyps, Ja fordert die Spalte ausdrücklich an, Nein schließt sie aus dem Basisschema aus. Dies ist von Is Required, Read Only und Hidden getrennt. Siehe [Use AI: Standard, Ja oder Nein](editing-and-deleting-columns.md#use-ai-standard-ja-oder-nein). |
| **Actions** | Übersetzungs-Symbol: den Dialog *Update translation key* öffnen. Info-Symbol: woher die angezeigte Bezeichnung stammt (Ihre Übersetzung, der Standard, der Schlüssel). Drei-Punkte-Menü: *Delete*, nur für Spalten, die Ihre Organisation angelegt hat; Standardspalten können nur ausgeblendet werden. |

Über der Liste filtert ein **Suchfeld** die Zeilen (es durchsucht alle Zellen). Die Spalten der Liste lassen sich per Drag-and-drop umordnen; diese Reihenfolge wird nur in Ihrem Browser gespeichert. Zwei Schaltflächen:

* **Create new table**: eine zweite Positionstabelle für den Dokumenttyp (zum Beispiel eine Tabelle für Nebenkosten neben der Artikeltabelle). Der Dialog fragt nach einem *Table name*: Er wird in Großbuchstaben gespeichert, darf Buchstaben, Zahlen, Bindestrich und Unterstrich enthalten (keine Leerzeichen) und muss eindeutig sein.
* **Add new table column**: öffnet den Dialog, der unter [Neue Spalte hinzufügen](adding-a-new-column.md) beschrieben ist.

## Standardspalten und eigene Spalten

Jeder Dokumenttyp wird mit einer Reihe von Standardspalten ausgeliefert (für Rechnungen: Artikelnummer, Beschreibung, Menge, Einzelpreis, Gesamtbetrag, Steuer, …). Sie gehören zu DocBits und nicht zu Ihrer Organisation, daher können sie nicht gelöscht werden; blenden Sie sie stattdessen aus. Spalten, die Sie selbst hinzufügen, gehören zu Ihrer Organisation und können gelöscht werden.

{% hint style="info" %}
**Änderungen gelten nur für neue Dokumente.** Eine Spalte, die Sie hinzufügen, ausblenden oder löschen, erscheint bei Dokumenten, die nach der Änderung hochgeladen oder neu gestartet werden. Dokumente, die sich bereits im Dashboard befinden, behalten ihre Tabelle so, wie sie extrahiert wurde. Starten Sie ein Dokument neu, um die neue Konfiguration zu übernehmen.
{% endhint %}

## Verwandte Seiten

* [Zweck und Verwendung](purpose-and-use.md): wo Tabellenspalten erscheinen
* [Neue Spalte hinzufügen](adding-a-new-column.md)
* [Spalten bearbeiten und löschen](editing-and-deleting-columns.md)
* [Bewährte Vorgehensweisen](best-practices-2.md)
* [Fehlerbehebung](troubleshooting-1.md)
* [Structured Output für Tabellen](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md): wie die KI die Spalten verwendet
* [Positionsfelder und Tabellen trainieren](../../../../setup/document-training/training-line-fields-table-training/README.md): DocBits beibringen, wo sich die Tabelle eines Lieferanten befindet
* [KI-Tabelle](../../../../../end-user-and-partner-section/end-user-section/ai-table/README.md): was der Benutzer in der Validierungsmaske sieht
