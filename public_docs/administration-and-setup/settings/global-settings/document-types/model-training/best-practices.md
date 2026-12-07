# Bewährte Vorgehensweisen

* **Verwenden Sie repräsentative Muster.** Importieren Sie mehrere Dokumente je Layout und Lieferant, den Sie verarbeiten, nicht viele Kopien desselben Dokuments. Stellen Sie sicher, dass jedes Muster wirklich zu dem Dokumenttyp gehört, den Sie trainieren.
* **Importieren Sie nur PDF-Dateien** und wählen Sie im Uploader das passende **Amount & Date Format**. Siehe [Beispieldokumente importieren](import-data-model-training.md).
* **Halten Sie Testdokumente getrennt.** Testen Sie nie mit Dokumenten, die Sie für das Training verwendet haben. Siehe [Das Modell testen](testing-the-model.md).
* **Prüfen Sie nach jedem Training.** Führen Sie die **Test-Klassifizierung** mit Dokumenten Ihrer wichtigsten Dokumenttypen aus, nicht nur mit dem, für den Sie trainiert haben.
* **Räumen Sie die Liste auf.** Löschen Sie Muster, die falsch oder nicht mehr repräsentativ sind (Delete lässt sich nicht rückgängig machen), und trainieren Sie erneut. Siehe [Trainingsdaten verwalten](manage-training-data.md).
* **Trainieren Sie zuerst in einer Testorganisation**, wenn Sie für eine Kundenumgebung arbeiten, und trainieren Sie in der Produktion erst, wenn die Ergebnisse gut sind.
