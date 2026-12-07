# Erstellen und Bearbeiten von Skripten

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits-Dokumentskripte: individuelle Logik im Dokumenten-Workflow automatisieren
{% endembed %}

Erstellen Sie ein Skript, wenn DocBits Ihre eigene Regel auf jedes Dokument eines Dokumenttyps anwenden soll. Skripte werden in Python geschrieben; der Editor hat keine Sprachauswahl. Sie benötigen das Modul **Document Script** (sonst fehlt der Link **Skripte**) und ein Administratorkonto (sonst zeigt der Editor eine Karte **Kein Zugriff**). Diese Seite erklärt den Editor und zeigt ein erstes funktionierendes Beispiel. Das Ein- und Ausschalten von Skripten, Versionen und die Ausführungsreihenfolge behandelt [Skriptaktivierung und -verwaltung](script-activation-and-management.md).

## Ein Skript erstellen

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen** und wählen Sie auf der Karte des Dokumenttyps **Skripte**.
2. Klicken Sie auf **Neu**. Der Skript-Editor öffnet sich.
3. Füllen Sie die Felder oben im Editor aus:

| Feld | Bedeutung |
| --- | --- |
| **Name** | Ein aussagekräftiger Name, der den Zweck des Skripts beschreibt. |
| **Dokumenttyp** | Der Dokumenttyp, für den das Skript gilt. |
| **Untertyp des Dokuments** | Optional. Beschränkt das Skript auf einen Dokument-Untertyp. |
| **Auslöser Ein** | Wann das Skript läuft, zum Beispiel **After Extraction** oder **Before Validation**. Siehe die Liste unter [Skripte](README.md). |
| **Execution order** | Eine ganze Zahl ab 0. Bei Skripten mit **demselben Auslöser** laufen kleinere Zahlen zuerst; Skripte mit unterschiedlichen Auslösern laufen in der Reihenfolge der Verarbeitungsschritte, und **All** läuft zuletzt. |

4. Schreiben Sie den Code. Jedes Skript erhält das Dokument als `document_data`; die verfügbaren Funktionen beschreibt [Skripterstellung in DocBits](scripting-in-docbits/README.md). Ein neues Skript beginnt mit einer Vorlage. Die Symbolleiste des Editors bietet **Format**, **Undo Unsaved Changes**, **Save**, den KI-Chat ([KI-Assistent im Skript-Editor](script-ai-assistant.md)) und **Show Version History**.
5. Klicken Sie auf **Speichern**.

<figure><img src="../../../../../.gitbook/assets/s150-bildschirmfoto-2024-05-08-um-09-43-37-de.png" alt="Editor für ein neues Skript mit der bereitgestellten Startvorlage"><figcaption><p>Editor für ein neues Skript mit der bereitgestellten Startvorlage.</p></figcaption></figure>

## Ein erstes Beispiel

Dieses Skript ordnet Währungssymbole und -wörter ISO-Codes zu. Stellen Sie **Auslöser Ein** auf **After Extraction** und den Dokumenttyp auf **Rechnung**.

```python
currency_map = {
    "€": "EUR",
    "EURO": "EUR",
    "$": "USD",
    "£": "GBP"
}
currency_value = get_field_value(document_data, "currency", None)
if currency_value:
    currency_value = currency_value.upper()
    if currency_value in currency_map:
        currency_value = currency_map[currency_value]
    set_field_value(document_data, "currency", currency_value)
```

Weitere Beispiele finden Sie bei den [Beispielskripten](scripting-in-docbits/sample-scripts/README.md).

## Bevor Sie sich auf ein Skript verlassen

Ein aktives Skript läuft bei jedem neuen Dokument des Dokumenttyps. Prüfen Sie nach dem Speichern den Status **Aktiv/Inaktiv**, testen Sie das Skript, indem Sie repräsentative Dokumente verarbeiten (der Editor hat keine Schaltfläche **Test**), und lassen Sie es inaktiv, bis das Ergebnis stimmt. Siehe [Testen von Skripten](testing-scripts.md).

Um ein bereits veröffentlichtes Skript zu ändern, erstellen Sie aus seinem Versionsverlauf einen Entwurf; siehe [Skriptaktivierung und -verwaltung](script-activation-and-management.md).
