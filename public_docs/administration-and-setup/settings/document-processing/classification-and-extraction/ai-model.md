# AI Model

## Übersicht

Die Einstellung **AI Model** legt fest, welches KI-Modell während der Dokumentenverarbeitung standardmäßig für die **Feldextraktion** und die **Tabellenextraktion** verwendet wird.\
Die Wahl des Modells beeinflusst Extraktionsqualität, Verarbeitungszeit und Token-Kosten. Die Kosten richten sich nach Ihren Vertragsbedingungen.

## So greifen Sie zu

1.  Navigieren Sie zu **Settings** → **Document Processing** → **Classification and Extraction** → **General**

    <figure><img src="../../../../.gitbook/assets/site-complete-global-ai-model-options-de.png" alt="Der Bereich Extraction der Einstellungen für Klassifizierung und Extraktion mit geöffnetem Menü AI Model"><figcaption><p>Das Menü <strong>AI Model</strong> in den Extraktionseinstellungen.</p></figcaption></figure>
2.  Klappen Sie **Extraction** auf und suchen Sie die Einstellung **AI Model**.



## KI-Modell-Optionen

Das aktuelle Menü bietet **Full**, **Fast**, **Nexus**, **Nexus Flash**, **Auto** und **Auto Nexus**. Das sind Produktstufen, keine Modellnamen von Anbietern. Verfügbare Optionen, zugrunde liegende Modelle und Token-Kosten können sich ändern; prüfen Sie daher die aktuellen Kosten in Ihren Vertragsbedingungen.

| Option | Wann Sie sie verwenden |
| --- | --- |
| **Full** | Komplexe Layouts, bei denen die Extraktionsqualität am wichtigsten ist; prüfen Sie Verarbeitungszeit und Kosten. |
| **Fast** | Alltagsdokumente, bei denen Geschwindigkeit zählt; der Name garantiert nicht für jedes Dokument ein bestimmtes Ergebnis. |
| **Nexus** | Alternative Stufe; vergleichen Sie sie mit derselben Dokumentstichprobe, bevor Sie wechseln. |
| **Nexus Flash** | Schnellere Variante der Nexus-Stufe; prüfen Sie Qualität und Laufzeit bei Ihren Layouts. |
| **Auto** | DocBits wählt automatisch eine Stufe; prüfen Sie Ergebnisse und Kosten. |
| **Auto Nexus** | Automatische Auswahl innerhalb der Nexus-Stufen; prüfen Sie Ergebnisse und Kosten. |

Die genauen Auswahlregeln der automatischen Optionen werden hier nicht beschrieben. Lassen Sie vor einem Modellwechsel dieselbe Stichprobe repräsentativer Dokumente mit jedem Kandidaten laufen.

Hat die aktuelle Extraktionsvorlage keine Überschreibung, greift ihre Modelleinstellung auf die Konfiguration der Organisation zurück. Ein nicht gesetzter lieferantenspezifischer Wert bedeutet nicht allgemein Fast. Vergleichen Sie eine feste Stichprobe, bevor Sie Modelle wechseln; ein Modellwechsel allein garantiert weder Feldvalidierung noch PO-Abgleich, Freigabe oder erfolgreichen Export.



## KI-Modell-Zuweisungstabelle

Der **Validierungsbildschirm** bietet einen Einstieg für lieferantenspezifische Modelle. Die Überschreibung wird für die Organisation und die aktuelle Extraktionsvorlage (`tfidf_id`) gespeichert; sie aktualisiert nicht bedingungslos jede Vorlage oder jedes historische Dokument desselben Lieferanten.\
\
Weitere Informationen finden Sie in der entsprechenden Dokumentation [hier](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md).

Die Zuweisungstabelle fasst vorlagenbezogene Extraktionspräferenzen zusammen. Die Spalten hängen von der Produktversion ab; prüfen Sie die aktuellen Überschriften für Lieferantenzuordnung, Modell, Extraktionsoptionen und Änderungsinformationen:

* **Supplier ID** – Die eindeutige Kennung des Lieferanten
* **AI Model** – Die für diesen Vorlageneintrag konfigurierte Stufe
* **Use Structured Extraction (AI)**, falls vorhanden – Die Präferenz für strukturierte Extraktion dieses Eintrags
* **E-Text** – Gibt an, ob die E-Text-Funktion aktiviert ist
* **Created By / Modified By / Created On / Modified On** – Wer den Eintrag gesetzt hat und wann
* **Action** – Enthält die Option, den Eintrag zu löschen



### Eintrag löschen – Vorlagenbezogene Überschreibungen entfernen

Bevor ein Administrator einen Eintrag löscht, sollte er die zugehörige Extraktionsvorlage und alle darin enthaltenen Präferenzen feststellen. Das Löschen kann mehrere Überschreibungen der Vorlage entfernen, nicht nur die Modelleinstellung:

1.  Klicken Sie in der Spalte **Action** neben dem Lieferanteneintrag auf die drei Punkte und wählen Sie **Delete**.


2.  Ein Bestätigungsdialog erscheint – bestätigen Sie, dass Sie den Eintrag löschen möchten.



Nach dem Löschen liest die weitere Verarbeitung die anwendbare Organisationskonfiguration und die Rückfallwerte für diese Vorlage. Andere Vorlagen desselben Lieferanten können eigene Überschreibungen behalten. Das Löschen verarbeitet historische Dokumente nicht automatisch erneut.

## Einstellungen und Überschreibungen

Structured Output ist eine eigene Einstellung, getrennt von der Modellstufe. Ändern Sie sie unter **More options** am Dokument; mit der Bestätigung wird die Überschreibung gespeichert und dieses Dokument neu gestartet. Die Anzeigen in der Einstellungsliste sind schreibgeschützt. Das Löschen eines Präferenzeintrags kann mehrere Überschreibungen zugleich entfernen. Siehe [Structured Output für Tabellen](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
