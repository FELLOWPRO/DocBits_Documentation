# Fehlerbehebung

{% embed url="https://youtu.be/fQUIrp-qz9c" %}
DocBits-Anleitung für Support-Tickets: Fehler melden, Dateien anhängen und schneller Hilfe erhalten
{% endembed %}

Häufige Situationen bei der Konfiguration von Dokumenttypen. Die in der Tabelle genannten Einstellungsseiten erklären jeden Bereich im Detail.

| Symptom | Was zu prüfen ist |
| --- | --- |
| Ein Dokumenttyp verarbeitet keine Dokumente. | Öffnen Sie **Settings → Document Processing → Document Types** und prüfen Sie, ob der Schalter **Aktivieren** auf der Karte eingeschaltet ist. Ein neu angelegter eigener Typ bleibt inaktiv, bis Sie ihn einschalten. Der Schalter **Extraktion** wählt nur den Extraktionsmodus (Flex oder Fix); er schaltet den Typ weder ein noch aus. Siehe [Einen Dokumenttyp aktivieren oder deaktivieren](activation.md). |
| Ein Link wie Validierungsregeln, Transformationsregeln, Skripte oder E-Doc fehlt auf der Karte. | **Layouts**, **Felder**, **Tabellen**, **Modelltraining** und **Dokument-Untertypen** werden immer angezeigt. Validierungsregeln, Transformationsregeln, Skripte, E-Doc und Protokolle erscheinen nur, wenn die jeweilige Funktion für den Typ oder die Organisation eingeschaltet ist. Eigene Validierungsregeln schalten Sie je Dokumenttyp unter dem Zahnrad ein. Siehe [Dokumenttypen](README.md). |
| Ein Feld wird nicht oder falsch extrahiert. | Prüfen Sie das Feld unter **Felder** (Gruppe, technischer Name, Schwellenwerte für OCR und Abgleichswert). Wird das Feld auf dem Beispieldokument falsch erfasst, liegt die Ursache in den Feldeinstellungen oder im trainierten Modell, nicht im Layout. Siehe [Felder](fields/README.md) und [Modelltraining](model-training/README.md). |
| Ein Feld oder eine Spalte fehlt auf dem Validierungsbildschirm. | Prüfen Sie, ob das Feld im Layout platziert ist (Layout Builder, Reiter **Felder**, Filter **Nicht verwendet**) und ob es nicht als verborgen eingestellt ist. Siehe [Fehlerbehebung im Layout Manager](layout-manager/troubleshooting.md). |
| Eine neue oder geänderte Tabellenspalte erscheint nicht bei vorhandenen Dokumenten. | Spaltenänderungen gelten für Dokumente, die nach der Änderung hochgeladen oder neu gestartet werden. Starten Sie das Dokument neu. Siehe [Tabellenspalten](table-columns/README.md). |
| Dokumente werden durch die Validierung blockiert oder die integrierten Betragsprüfungen sind verschwunden. | Solange eigene Validierungsregeln für einen Typ eingeschaltet sind, ersetzen Ihre Regeln die integrierten Betragsprüfungen. Legen Sie die Prüfungen, auf die Sie sich verlassen, neu an, oder sehen Sie sich die Regelprotokolle an. Siehe [Eigene Validierungsregeln](custom-validation-rules.md). |
| Ein Wert ist nach der Extraktion falsch. | Transformationsregeln korrigieren Werte nach der Extraktion und vor der Validierung. Prüfen Sie die Reihenfolge der Regeln und die Regelprotokolle. Siehe [Transformationsregeln](transformation-rules/README.md). |
| Ein Testtyp ist in der Liste aufgetaucht. | **Weiter** im Dialog zum Anlegen speichert den neuen Typ sofort. Vermeiden Sie Testnamen in einer Produktivorganisation; ein eigener Typ lässt sich mit dem Papierkorb-Symbol auf seiner Karte löschen (seine Felder, Gruppen, Tabellen und Regeln werden entfernt, vorhandene Dokumente nicht), Standardtypen lassen sich nicht löschen. Siehe [Dokumenttypen hinzufügen und bearbeiten](adding-editing-document-types.md). |
