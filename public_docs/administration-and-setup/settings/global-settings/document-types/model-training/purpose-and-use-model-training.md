# Zweck und Verwendung: Modelltraining

Das Modelltraining verbessert, wie DocBits Ihre Dokumente erkennt. Sie stellen PDF-Beispieldokumente eines Dokumenttyps bereit, starten das Training, und DocBits entscheidet damit für neue Dokumente, zu welchem Dokumenttyp und welcher Origin sie gehören.

## Wann Sie trainieren sollten

* Neue Lieferanten oder Layouts werden als falscher Dokumenttyp klassifiziert.
* Sie haben einen Dokumenttyp hinzugefügt und möchten, dass DocBits ihn automatisch erkennt.
* Bei vielen Dokumenten eines Dokumenttyps muss der Typ manuell korrigiert werden.

Training ist nicht bei jeder Änderung nötig. Fehlende oder falsche Feldwerte werden durch [Feldeinstellungen](../fields/README.md), [Skripte](../script/README.md) oder die Tabellen- und Extraktionskonfiguration behandelt, nicht durch das Modelltraining.

## Was es ändert und worauf Sie achten sollten

* DocBits trainiert außerdem jede Stunde automatisch neu, auch aus exportierten und manuell korrigierten Dokumenten. Ein Klick auf **Modell trainieren** lässt eine Änderung nur früher wirksam werden.
* Das Training ändert das Modell Ihrer gesamten Organisation, nicht nur eines Dokumenttyps, und gilt nur für neue Dokumente. Bereits klassifizierte Dokumente werden nicht geändert. Es gibt kein Zurücksetzen und keinen Versionsverlauf des Modells.
* Nach dem Training werden neue Dokumente mit dem aktualisierten Modell klassifiziert. Prüfen Sie anschließend einige Dokumente Ihrer wichtigsten Dokumenttypen, denn ein geändertes Modell kann auch ändern, wie andere Dokumente erkannt werden.
* Nehmen Sie in einer Kundenumgebung Änderungen in einer Testorganisation vor und testen Sie sie dort, bevor Sie in der Produktion trainieren.

Nächste Schritte: [Beispieldokumente importieren](import-data-model-training.md), [Trainingsdaten verwalten](manage-training-data.md), [Das Modell testen](testing-the-model.md).
