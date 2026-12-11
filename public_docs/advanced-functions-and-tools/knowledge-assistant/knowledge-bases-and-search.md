# Wissensbasen: was gelesen wird und wie Sie fragen

Wenn Sie eine Wissensbasis anlegen, legen Sie **nicht** fest, was der Assistent extrahieren soll. Es gibt keine Feldliste und keine Extraktionsvorlage je Wissensbasis. Der Assistent liest den **gesamten Text** jedes hochgeladenen Dokuments und antwortet daraus. Diese Seite erklärt, was das für das Anlegen einer Wissensbasis und für Ihre Fragen bedeutet.

## Was automatisch gelesen wird

| Inhalt | Wie er gelesen wird |
| --- | --- |
| Text in PDF-, Word-, Markdown- und Textdateien | Vollständig gelesen und in Abschnitte zerlegt. |
| Tabellen in PDF und Excel | **Zeile für Zeile** gelesen. |
| Gescannte PDFs und Fotos | Per Texterkennung gelesen, danach wie jeder andere Text durchsuchbar. |
| Eine kurze Zusammenfassung je Dokument | Wird automatisch geschrieben, nachdem der Text gelesen wurde. |

Alles im Dokument kann erfragt werden, zum Beispiel eine Lieferscheinnummer, ein Fertigungsauftrag oder eine Lieferadresse. Sie müssen diese Werte nicht vorher benennen.

{% hint style="info" %}
Das Extrahieren von **Feldern** wie Rechnungsnummer, Betrag oder Lieferant ist eine andere Funktion: die Dokumentverarbeitung in DocBits. Summen, Listen und Filter über viele Dokumente kommen aus dem DocBits-Dashboard, nicht vom Wissensassistenten.
{% endhint %}

## Name und Beschreibung beim Anlegen einer Wissensbasis

| Feld | Was es tut |
| --- | --- |
| Name | Erscheint in der Liste und im Fragefeld, wenn Sie die Wissensbasis auswählen. |
| Beschreibung | Optional. Der Assistent sieht die ersten 240 Zeichen, wenn er zwischen mehreren Wissensbasen wählen muss. Sie ändert **nicht**, was gelesen oder gefunden wird. |

Eine leere Beschreibung ist in Ordnung, solange Sie die Wissensbasis selbst auswählen (siehe unten). Hat Ihre Organisation mehrere Wissensbasen, schreiben Sie eine Zeile, die sagt, was die Dokumente sind, zum Beispiel „Lieferscheine und Auftragsbestätigungen von Pfaudler, 2025“.

## Nach einer bestimmten Nummer oder einem Namen fragen

1. **Wählen Sie die Wissensbasis** im Fragefeld (Schaltfläche **@**), damit der Assistent nur dort sucht.
2. **Schreiben Sie den Wert genau so, wie er im Dokument steht**, zusammen mit der Dokumentart und, wenn Sie sie kennen, der Bezeichnung. Zum Beispiel: „Welcher Fertigungsauftrag und welche Lieferungsnummer stehen im Lieferschein von Pfaudler? Ist 9353939 die Lieferungsnummer?“
3. **Öffnen Sie die Quelle** unter der Antwort und bestätigen Sie den Wert im Dokument.

Bezeichnungen in der Frage und im Dokument müssen nicht übereinstimmen. Ein Lieferschein kann „Lieferungsnr.“ drucken, wo Sie „Lieferungsnummer“ oder „Belegnummer“ schreiben. Am meisten hilft es, die Nummer selbst zu nennen.

## Wenn der Assistent einen Wert nicht findet, der im Dokument steht

* Prüfen Sie, ob das Dokument in der Wissensbasis **Completed** zeigt. Ein Dokument, das noch verarbeitet wird, wird noch nicht durchsucht.
* Wählen Sie die Wissensbasis des Dokuments mit **@**, statt alle Wissensbasen zu durchsuchen.
* Wählen Sie für das Dokument **Dokument neu aufbauen**, warten Sie, bis es **Completed** zeigt, und fragen Sie erneut. Das liest und indexiert das Dokument neu.
* Sagt die Antwort weiterhin, dass sie den Wert nicht verifizieren kann, melden Sie dem Support den **Dokumentnamen und den Wert**.

Siehe auch [Fehlerbehebung](troubleshooting.md) und [Was Company Brain kann und was nicht](what-it-can-and-cannot-do.md).
