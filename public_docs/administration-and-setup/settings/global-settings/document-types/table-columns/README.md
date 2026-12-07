# Tabellenspalten

Tabellenspalten legen fest, welche Spalten die Positionstabelle eines Dokumenttyps hat: was DocBits in jede Spalte extrahiert, was der Benutzer in der Validierungsmaske sieht und was beim Export an das ERP gesendet wird.

**Wo:** Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Karte des Dokumenttyps → Link **Tabellen** (die Seite heißt *Tabellenspalten*). Nur Administratoren können sie öffnen. Diese Seite konfiguriert die Spalten der Positionstabelle, nicht die Spalten des Dashboards.

<figure><img src="../../../../../.gitbook/assets/table-columns-use-ai-20261207-de.png" alt="Die Liste Tabellenspalten des Dokumenttyps Rechnung mit geöffnetem Dropdown KI Nutzen einer Spalte: Standard, Ja und Nein"><figcaption><p>Die Liste Tabellenspalten. Das Dropdown KI Nutzen einer Spalte bietet Standard, Ja und Nein.</p></figcaption></figure>

## Was Sie sehen

Jede Zeile ist eine Spalte einer Tabelle. Die Liste zeigt:

| Spalte | Bedeutung |
|---|---|
| **Spaltenname** | Technischer Name, aus dem Titel erzeugt (Großbuchstaben, Unterstriche). Wird in Skripten, Export-Mappings und der API verwendet. Kann später nicht geändert werden. |
| **Titel** | Bezeichnung, die in der Validierungsmaske angezeigt wird. Klicken Sie auf den Titel, um ihn direkt zu bearbeiten, oder verwenden Sie das Übersetzungs-Symbol in der Spalte *Aktionen* (*Übersetzungsschlüssel aktualisieren*). |
| **Spaltentyp** | Amount, STRING, Date, Number oder BOOLEAN. Bestimmt Validierung und Formatierung. |
| **Name Der Tabelle** | Die Tabelle, zu der die Spalte gehört, zum Beispiel `INVOICE_TABLE`. |
| **Ist Erforderlich** | Das Dokument kann nicht freigegeben werden, solange diese Spalte in einer beliebigen Zeile leer ist. |
| **Schreibgeschützt** | Benutzer sehen den Wert, können ihn aber nicht bearbeiten. |
| **Versteckt** | Die Spalte wird weder angezeigt noch exportiert. Damit schalten Sie Standardspalten ab, die Sie nicht benötigen. |
| **KI Nutzen** | Dreistufige KI-Auswahl: Standard übernimmt die KI-Vorgabe des Dokumenttyps, Ja fordert die Spalte ausdrücklich an, Nein schließt sie aus dem Basisschema aus. Dies ist von Ist Erforderlich, Schreibgeschützt und Versteckt getrennt. Siehe [Use AI: Standard, Ja oder Nein](editing-and-deleting-columns.md#use-ai-standard-ja-oder-nein). |
| **Aktionen** | Übersetzungs-Symbol: den Dialog *Übersetzungsschlüssel aktualisieren* öffnen. Info-Symbol: woher die angezeigte Bezeichnung stammt (Ihre Übersetzung, der Standard, der Schlüssel). Drei-Punkte-Menü: *Löschen*, nur für Spalten, die Ihre Organisation angelegt hat; Standardspalten können nur ausgeblendet werden. |

Über der Liste filtert ein **Suchfeld** die Zeilen (es durchsucht alle Zellen). Die Spalten der Liste lassen sich per Drag-and-drop umordnen; diese Reihenfolge wird nur in Ihrem Browser gespeichert. Zwei Schaltflächen:

* **Neue Tabelle erstellen**: eine zweite Positionstabelle für den Dokumenttyp (zum Beispiel eine Tabelle für Nebenkosten neben der Artikeltabelle). Der Dialog fragt nach einem *Name Der Tabelle*: Er wird in Großbuchstaben gespeichert, darf Buchstaben, Zahlen, Bindestrich und Unterstrich enthalten (keine Leerzeichen) und muss eindeutig sein.
* **Neue Tabellenspalte hinzufügen**: öffnet den Dialog, der unter [Neue Spalte hinzufügen](adding-a-new-column.md) beschrieben ist.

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
