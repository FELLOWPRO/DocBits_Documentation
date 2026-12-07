# Testen von Skripten

Ein Skript ändert Dokumentdaten automatisch. Ein fehlerhaftes Skript kann falsche Werte in jedes Dokument eines Dokumenttyps schreiben; testen Sie daher jedes Skript, bevor es mit echten Dokumenten läuft. Das ist in Kundenumgebungen wie Sandbox, Demo und Produktion besonders wichtig.

Der Skript-Editor hat keine Schaltfläche **Test**. Sie testen ein Skript, indem Sie echte oder Testdokumente verarbeiten, wie unten beschrieben.

## So testen Sie ein Skript

1. **Arbeiten Sie zuerst in einer Testorganisation oder einer Entwicklungsumgebung.** Probieren Sie ein neues Skript nicht in der Produktion aus.
2. **Halten Sie das Skript während des Tests inaktiv.** Legen Sie das Skript oder einen Entwurf der geänderten Version an und lassen Sie es inaktiv oder schalten Sie es aus. Siehe [Skriptaktivierung und -verwaltung](script-activation-and-management.md): Eine veröffentlichte Version ist schreibgeschützt, Änderungen erfolgen daher in einem Entwurf, der erst aktiv wird, wenn er bereit ist.
3. **Wählen Sie repräsentative Dokumente.** Nehmen Sie ein normales Dokument, Dokumente mit fehlenden Werten und ein Dokument mit ungewöhnlichen Werten wie anderen Währungen oder Daten.
4. **Schalten Sie das Skript ein und verarbeiten Sie die Dokumente.** Laden Sie sie hoch oder starten Sie vorhandene Testdokumente neu, damit das Skript an seinem Auslöser läuft.
5. **Prüfen Sie das Ergebnis.** Vergleichen Sie die Feldwerte mit Ihren Erwartungen. Im Validierungsbildschirm eines Dokuments listet das Skriptprotokoll die gelaufenen Skripte (Name, Auslöser, Status, letzte Ausführung und Zeitaufwand), sodass Sie sehen, ob Ihr Skript gelaufen und ob es fehlgeschlagen ist.
6. **Korrigieren und wiederholen.** Bearbeiten Sie den Entwurf, speichern Sie ihn und führen Sie dieselben Dokumente erneut aus, bis das Ergebnis stimmt.
7. **Ausrollen.** Machen Sie die getestete Version in der Zielumgebung aktiv und prüfen Sie die ersten echten Dokumente.

## Typische Fehler

* Ein falscher **Auslöser Ein** oder eine falsche **Execution order**: Das Skript läuft zu früh oder zu spät oder nach einem anderen Skript, das sein Ergebnis überschreibt. Die Ausführungsreihenfolge sortiert nur Skripte mit demselben Auslöser.
* Ein falsch geschriebener Feldname: `get_field_value` liefert dann den Standardwert, und `set_field_value` legt ein neues Feld an, statt das vorhandene zu füllen. Prüfen Sie die technischen Feldnamen auf der Seite [Felder](../fields/README.md).
* Ein Skript, das bei einem Dokument funktioniert, aber bei Dokumenten mit einem leeren Wert fehlschlägt: Testen Sie immer auch mit leeren Werten.

Schlägt das Skript fehl oder zeigt es keine Wirkung, prüfen Sie zuerst den Status im Skriptprotokoll, dann den Code. Der [KI-Assistent](script-ai-assistant.md) kann helfen, einen Fehler zu erklären.
