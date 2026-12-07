# Trainingsdaten verwalten

Die Trainingsliste auf der Seite [Modelltraining](README.md) zeigt die für den Dokumenttyp importierten Beispieldokumente mit ihrem Dateinamen. Trainingsbeispiele, die DocBits automatisch aus verarbeiteten Dokumenten sammelt, werden hier nicht aufgelistet; sie werden nur in **Exportiert** und **Unternehmen Σ** mitgezählt. Sie können Dokumente hinzufügen und wieder entfernen.

## Dokumente hinzufügen

Verwenden Sie **Import**, um PDF-Dokumente hinzuzufügen, siehe [Beispieldokumente für das Modelltraining importieren](import-data-model-training.md). Ein Dokument, das bereits in der Liste steht, lässt sich nicht zweimal hinzufügen.

## Dokumente entfernen

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen** und wählen Sie auf der Karte des Dokumenttyps **Model Training**.
2. Öffnen Sie in der Zeile des Dokuments unter **Aktionen** das Drei-Punkte-Menü und wählen Sie **Delete**.

Entfernen Sie Dokumente, die nicht repräsentativ sind, zu einem anderen Dokumenttyp gehören oder versehentlich importiert wurden. **Delete** wirkt sofort, fragt nicht nach einer Bestätigung und lässt sich nicht rückgängig machen.

Ein Trainingsdokument, seine Labels oder seine Metadaten lassen sich nicht bearbeiten. Um ein Muster zu korrigieren, löschen Sie es und importieren Sie die korrigierte Datei.

## Nach Änderungen

Klicken Sie erneut auf **Modell trainieren**, damit das Modell die geänderte Liste verwendet, und prüfen Sie das Ergebnis dann mit der [Test-Klassifizierung](testing-the-model.md).
