# Modelltraining

Die Seite selbst heißt **Modell trainieren** (Train Model). Nur Administratoren können sie öffnen.

<figure><img src="../../../../../.gitbook/assets/s150-docbits_model_training_overview-de.png" alt="Seite Modell trainieren eines Dokumenttyps mit Kennzahlen zu den Mustern, den Aktionen Import, Modell trainieren und Test-Klassifizierung sowie der Liste der Trainingsdokumente"><figcaption><p>Die Seite zeigt die Kennzahlen zu den Mustern, die Aktionen Import, Modell trainieren und Test-Klassifizierung sowie die Liste der Trainingsdokumente.</p></figcaption></figure>

## Überblick

Das Modelltraining bringt DocBits bei, wie es Ihre Dokumente erkennt. Administratoren importieren PDF-Beispieldokumente, starten das Training und prüfen anschließend mit neuen Dokumenten, ob DocBits den richtigen Dokumenttyp und die richtige Origin zuordnet. Wann sich ein Training lohnt, steht unter [Zweck und Verwendung](purpose-and-use-model-training.md).

Die Seite ist eine einzelne Seite: Sie hat keine Tabs, keinen Trainingsverlauf und kein Statuspanel.

Öffnen Sie die Seite unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen** und wählen Sie auf der Karte des Dokumenttyps **Model Training**.

## Wichtige Funktionen und Optionen

1. **Kennzahlen** (über der Liste):
   * **Muster**: Anzahl der importierten Beispieldokumente in der Liste darunter.
   * **Exportiert**: Anzahl der Dokumente, die Ihre Organisation verarbeitet hat und die DocBits automatisch als Trainingsbeispiele gesammelt hat (zum Beispiel exportierte oder manuell korrigierte Dokumente dieses Typs). Wird nur angezeigt, wenn der Wert größer als null ist.
   * **Unternehmen Σ**: alle Trainingsbeispiele dieses Dokumenttyps in Ihrer Organisation: importierte Muster plus die automatisch gesammelten. Wird nur angezeigt, wenn der Wert größer als null ist.
   * **Gesamt Σ**: dieselbe Zählung für diesen Dokumenttyp über alle Organisationen der Plattform. Es ist ein plattformweiter Zähler, keine Zählung Ihrer eigenen Dokumente. Wird nur angezeigt, wenn der Wert größer als null ist.
2. **Optionen für Training und Test**:
   * **Import**: fügt der Trainingsliste Beispieldokumente hinzu. Es werden nur PDF-Dateien akzeptiert. Siehe [Beispieldokumente für das Modelltraining importieren](import-data-model-training.md).
   * **Modell trainieren**: startet das Training des Klassifikationsmodells Ihrer gesamten Organisation, nicht nur dieses Dokumenttyps. Es verwendet Ihre importierten Muster und die Trainingsbeispiele, die DocBits automatisch gesammelt hat. Das Training läuft im Hintergrund und kann einige Minuten dauern. DocBits zeigt eine Meldung, wenn es gestartet ist, und prüft den Fortschritt etwa alle 10 Sekunden; nach 30 Minuten meldet die Seite, dass das Training noch läuft, es läuft aber auf dem Server weiter. Schlägt das Training fehl, erscheint eine Fehlermeldung.
   * **Test-Klassifizierung**: prüft, welchen Dokumenttyp und welche Origin DocBits einem von Ihnen hochgeladenen PDF-Dokument zuordnet. Siehe [Das Modell testen](testing-the-model.md).
3. **Liste der Trainingsdokumente**:
   * **Name**: Dateiname jedes importierten Trainingsdokuments.
   * **Aktionen** (das Drei-Punkte-Menü in jeder Zeile): **Delete** entfernt das Dokument sofort und ohne Bestätigung aus der Liste und lässt sich nicht rückgängig machen. Siehe [Trainingsdaten verwalten](manage-training-data.md).

## Voraussetzungen und Grenzen

* Nur Administratoren können die Seite öffnen.
* **Modell trainieren** und **Test-Klassifizierung** sind immer verfügbar; es gibt keine Mindestzahl importierter Dokumente. Ergebnisse sind nur mit genügend verschiedenen Mustern aussagekräftig.
* Ein Dokument, das bereits in der Liste steht, lässt sich nicht erneut importieren.
* Das Training betrifft die gesamte Organisation und gilt nur für **neue** Dokumente. Bereits klassifizierte Dokumente werden nicht erneut klassifiziert.
* Es gibt kein Zurücksetzen: Ein neues Training ersetzt das vorherige Modell, und es gibt keine Modellversionen, zu denen Sie zurückkehren könnten. Werden die Ergebnisse schlechter, korrigieren Sie die Trainingsliste und trainieren Sie erneut.
* DocBits trainiert außerdem jede Stunde automatisch neu, auch aus exportierten und manuell korrigierten Dokumenten, sodass sich das Modell auch ändert, wenn Sie nicht auf **Modell trainieren** klicken. Der Klick lässt die Änderung nur früher wirksam werden.
* Import und Training verändern, wie DocBits neue Dokumente erkennt. Prüfen Sie die Wirkung nach jedem Training mit **Test-Klassifizierung** und einigen echten Dokumenten.

## Häufige Probleme

| Problem | Was zu tun ist |
| --- | --- |
| Der Import wird als „invalid file type“ abgelehnt | Es können nur PDF-Dateien importiert werden. Konvertieren Sie andere Formate zuerst. |
| Der Import wird als „already uploaded“ abgelehnt | Das Dokument steht bereits in der Trainingsliste. Wählen Sie andere Dokumente. |
| Die Meldung sagt, das Training laufe noch | Das Training läuft im Hintergrund weiter. Warten Sie einige Minuten und führen Sie dann **Test-Klassifizierung** aus. |
| Die Test-Klassifizierung zeigt **Failed** | Der gefundene Dokumenttyp entspricht nicht diesem Dokumenttyp. Das Ergebnis zeigt nur das Badge **Failed**, ohne den gefundenen Typ oder Werte. Importieren Sie mehr und vielfältigere Muster dieses Typs, trainieren Sie erneut und testen Sie noch einmal. Siehe [Bewährte Vorgehensweisen](best-practices.md). |
