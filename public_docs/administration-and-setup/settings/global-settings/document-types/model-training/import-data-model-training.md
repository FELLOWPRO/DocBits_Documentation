# Beispieldokumente für das Modelltraining importieren

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-04-trainingsimport-de-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-04-trainingsimport-de-light-20261029.png" alt="Diagramm der Importschritte: PDF-Dokumente vorbereiten, das Format wählen, sie in die Trainingsliste importieren"></picture><figcaption><p>Beispieldokumente vorbereiten, importieren und prüfen</p></figcaption></figure>

Der Import fügt der Trainingsliste eines Dokumenttyps Beispieldokumente hinzu. Importierte Muster verwendet **Modell trainieren** zusammen mit den Trainingsbeispielen, die DocBits automatisch aus Ihren verarbeiteten Dokumenten sammelt.

## Die Dokumente vorbereiten

* Verwenden Sie PDF-Dateien. Andere Dateitypen werden mit der Meldung abgelehnt, dass nur PDF-Dateien hochgeladen werden können.
* Wählen Sie Dokumente, die die Layouts, Sprachen und Lieferanten repräsentieren, die Sie verarbeiten. Mehrere verschiedene Beispiele sind besser als viele Kopien desselben Layouts.
* Entfernen Sie Duplikate. Ein Dokument, das bereits in der Liste steht, wird als „already uploaded“ abgelehnt.
* Halten Sie Dokumente zum Testen getrennt von den Trainingsdokumenten. Siehe [Das Modell testen](testing-the-model.md).

## Die Dokumente importieren

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen** und wählen Sie auf der Karte des Dokumenttyps **Modell Training**.
2. Klicken Sie auf **Import**. Der Dialog **Dokument-Uploader** öffnet sich.
3. Wählen Sie das **Betrag und Datumsformat**, das zu den Dateien passt. Es wird als Origin des Musters gespeichert, und das ist es, was DocBits für die Origin Ihrer Dokumente lernt. `1.234,56` und `1,234.56` verwenden zum Beispiel unterschiedliche Trennzeichen, und `05/06/2026` wird gemäß dem gewählten Format gelesen.
4. Ziehen Sie die PDF-Dateien in den Dialog oder wählen Sie sie über das Upload-Feld aus.

<figure><img src="../../../../../.gitbook/assets/model-training-import-dialog-format-20261207-de.png" alt="Dialog Dokument-Uploader der Seite Modell trainieren mit Deutsch im Feld Betrag und Datumsformat, dem Bereich zum Ablegen von Dateien und dem Upload-Feld; keine Dateien ausgewählt"><figcaption><p>Der Dialog <strong>Dokument-Uploader</strong> mit gewähltem Format: Wählen Sie zuerst das Betrags- und Datumsformat und dann die Dateien.</p></figcaption></figure>

Nach dem Upload erscheinen die Dokumente in der Trainingsliste. Wird der Upload abgelehnt, nennt die Meldung den Grund (falscher Dateityp oder bereits hochgeladen).

## Nächster Schritt

Enthält die Liste genügend verschiedene Dokumente, klicken Sie auf der Seite [Modelltraining](README.md) auf **Modell trainieren**. Es gibt keine feste Mindestzahl an Dokumenten. Das Training gilt für Ihre gesamte Organisation, nicht nur für diesen Dokumenttyp.
