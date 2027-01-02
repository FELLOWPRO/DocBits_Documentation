# Templates

Ein Template beschreibt, **was** geprüft wird: welche Seite sich öffnet, was angeklickt oder ausgefüllt wird und was am
Ende sichtbar oder wahr sein muss. Es enthält keine Daten Ihrer Organisation. Werte, die je Organisation oder je Lauf
anders sind, etwa eine Dokument-ID, sind **Parameter**; sie kommen aus einer [Eingabe](inputs.md).

Öffnen Sie **Einstellungen → Testing**, Reiter **Templates**.

<figure><img src="../../../../.gitbook/assets/testing-04-templates-list-de.png" alt="Reiter Templates: Gruppen, Spalten und Aktionen"><figcaption><p>Reiter Templates: Gruppen, Spalten und Aktionen.</p></figcaption></figure>

## Die Liste lesen

Templates sind nach Kategorien gruppiert (zum Beispiel **Smoke-Prüfungen**, **Validierung**, **Dokumente**, **Export**).
Ein Klick auf den Gruppennamen klappt die Gruppe ein; ein roter Chip zählt Templates, deren letzter Lauf fehlgeschlagen
ist. **Templates suchen** filtert nach Namen.

| Spalte | Bedeutung |
|---|---|
| **Name** | Name des Templates, darunter seine ID. |
| **Ausführer** | **Runner**: läuft von dieser Seite aus in Ihrem Browser-Tab. **Playwright**: eine Prüfung Ihrer Testautomatisierung; sie lässt sich hier dokumentieren, aber nicht starten. |
| **Parameter** | Die Werte, die eine Eingabe liefern muss. *keine* heißt: Das Template läuft, wie es ist. |
| **Version** | Gespeicherte Versionen ändern sich nie. Eine Änderung wird als neue Version gespeichert. |
| **Art** | **integriert** (Schloss): Teil des Standardsatzes, für alle Organisationen gleich, nur lesbar. **eigenes**: Template Ihrer Organisation. **schreibt**: Das Template ändert Daten (lädt z. B. ein Dokument hoch) und braucht vor dem Start eine Bestätigung. |

Aktionen in der Zeile:

| Aktion | Wirkung |
|---|---|
| Download-Symbol (**Als JSON exportieren**) | Lädt die Templatedefinition als JSON-Datei herunter, etwa zum Aufbewahren oder zum Import in eine andere Organisation. |
| **Kopie bearbeiten** (integriert) / **Bearbeiten** (eigenes) | Öffnet den Template-Editor mit einer Kopie, die Sie ändern und als eigenes Template speichern. |
| **Eingabe anlegen** | Öffnet den Reiter [Eingaben](inputs.md) mit einer neuen Eingabe für dieses Template. Gestartet wird dort, nicht hier. |
| Papierkorb-Symbol (**Template löschen**) | Nur bei eigenen Templates, siehe *Eigenes Template löschen* weiter unten. |

<figure><img src="../../../../.gitbook/assets/testing-05-own-templates-de.png" alt="Eine Standardzeile und eine eigene Zeile mit ihren Aktionen"><figcaption><p>Eine Standardzeile und eine eigene Zeile mit ihren Aktionen.</p></figcaption></figure>

## Eigenes Template anlegen

Ein eigenes Template brauchen Sie, wenn kein Standard prüft, was Sie brauchen, oder wenn Sie eine geänderte Kopie eines Standards möchten.

**Von einem Standard aus:** in seiner Zeile **Kopie bearbeiten** wählen. **Leer beginnen:** **Neues Template** wählen.

Im Template-Editor:

1. Geben Sie den **Namen des Templates** ein und optional, wofür es da ist.
2. Wählen Sie **+ Schritt hinzufügen** und einen Baustein, zum Beispiel **Seite öffnen**, **Klicken**, **Ausfüllen**,
   **Auswählen**, **Warten auf**, **Text prüfen**, **Feld prüfen** oder **Status prüfen**. **Fertige Bausteine** fügen einen
   üblichen Ablauf auf einmal ein, etwa **Dokument hochladen** oder **Dokument hochladen und warten, bis es verarbeitet ist**. Die Schrittgruppen, die
   **Erweitert**-Einstellungen und die Aufräumschritte beschreibt [Schritte und fertige Bausteine](steps-and-blocks.md).
3. Machen Sie jeden Wert, der je Organisation oder Lauf anders ist, über die Parameter-Schaltfläche neben dem Wert zum
   Parameter. Er erscheint unter **Eingaben · ändern sich je Lauf**, mit Typ (**Text**, **Zahl**, **Ja/Nein**,
   **Server-Testdatei**), **Standardwert** und **Pflicht**, wenn er ausgefüllt werden muss.
4. Wählen Sie **Speichern**. Um den Entwurf einmal ohne Speichern zu testen, wählen Sie **Einmal ausführen**.

Um das Element eines Schritts durch Zeigen in der Anwendung zu wählen, nutzen Sie **In der App auswählen**
([Element in der App auswählen](pick-in-app.md)).

Schritte, die Daten ändern (etwa ein Dokument hochladen), sind mit **schreibt Daten** markiert. Ein Template mit solchen
Schritten fragt bei jedem Start nach einer Bestätigung.

<figure><img src="../../../../.gitbook/assets/testing-07-composer-de.png" alt="Template-Editor mit zwei Schritten und einem Parameter"><figcaption><p>Template-Editor mit zwei Schritten und einem Parameter.</p></figcaption></figure>

Hat inzwischen jemand dieselbe Version dieses Templates gespeichert (zum Beispiel in einem anderen Tab), behält DocBits
Ihren Entwurf und bietet **Als nächste freie Version speichern** oder **Neueste Version laden** an.

## Eine Extraktions-Regression anlegen

Erkennt DocBits nach einem Update noch dieselben Rechnungsnummern und Beträge? Mit einer Extraktions-Regression vergleichen Sie die Ergebnisse mit bekannten Werten. Öffnen Sie den Reiter **Templates** und wählen Sie neben **Neues Template** die Schaltfläche **Neue Extraktions-Regression**.

<figure><img src="../../../../.gitbook/assets/testing-regression-entry-0102-de.png" alt="Schaltflächen JSON importieren, Neues Template und Neue Extraktions-Regression im Reiter Templates" width="628"><figcaption><p>Öffnen Sie die Extraktions-Regression rechts neben Neues Template.</p></figcaption></figure>

{% hint style="warning" %}
Führen Sie den Test in einer Testumgebung oder einer Testorganisation aus. Bei jedem Lauf lädt DocBits die Dateien als neue Dokumente hoch. Damit starten Extraktion, Validierungsregeln und Workflows. Je nach Konfiguration können auch Exporte und Benachrichtigungen ausgelöst werden. Ein Lauf kann Kontingent verbrauchen.
{% endhint %}

<figure><img src="../../../../.gitbook/assets/testing-regression-wizard-0102-de.png" alt="Assistent für die Extraktions-Regression mit dem ersten Schritt Dateien und Felder und dem Hinweis zum Testlauf"><figcaption><p>Wählen Sie zuerst die Testdateien und die Felder, deren Werte Sie vergleichen möchten.</p></figcaption></figure>

1. **Dateien und Felder**. Wählen Sie bis zu 50 Testdateien Ihrer Organisation aus. Über **Testdateien hochladen** können Sie weitere Dateien hinzufügen. Wählen Sie den Dokumenttyp und bis zu 20 Prüffelder je Template aus. Sie können auch den technischen Feldnamen eingeben.
2. **Erwartete Werte**. Jede Zeile steht für eine Datei, jede Spalte für ein Feld. Geben Sie die Werte wie in der Validierung ein oder übernehmen Sie sie aus einem bereits validierten Dokument Ihrer Organisation. Eine leere Zelle prüft nur, ob das Feld einen Wert enthält. Eindeutige Zahlen und Datumsangaben erkennt DocBits unabhängig vom Format, etwa 1.234,50 und 1234.50 oder 31.01.2026 und 2026-01-31.
3. **Benennen und speichern**. Geben Sie einen Namen ein und speichern Sie das Template. Bei zu vielen Dateien oder Feldern verteilt der Assistent die Prüfung auf mehrere nummerierte Templates und speichert sie gemeinsam.

Starten Sie das gespeicherte Template wie gewohnt. Nach der Verarbeitung prüft DocBits jedes gewählte Feld. Eine Abweichung stoppt die übrigen Prüfungen nicht. DocBits löscht die Testdokumente anschließend bis auf diejenigen mit Abweichungen. Diese können Sie in der Abweichungstabelle öffnen. Die Ergebnisse finden Sie unter [Protokolle und Verlauf](logs.md).

## Template aus JSON importieren

1. Wählen Sie **JSON importieren**.
2. Wählen Sie **JSON-Datei hochladen** oder fügen Sie die Definition in **Testdefinition (JSON) einfügen** ein.
3. Wählen Sie **Prüfen**. DocBits prüft die Definition im Browser und auf dem Server und listet Probleme auf.
4. Wählen Sie **Als Vorlage speichern**, um sie zu Ihren Templates hinzuzufügen, oder **Einmal ausführen**, um sie ohne Speichern zu testen.

<figure><img src="../../../../.gitbook/assets/testing-06-import-dialog-de.png" alt="Dialog Test importieren mit geprüfter Definition"><figcaption><p>Dialog Test importieren mit geprüfter Definition.</p></figcaption></figure>

Das Format beschreibt die Seite [Für Entwickler](for-developers.md).

## Eigenes Template löschen

1. Wählen Sie in der Zeile Ihres eigenen Templates das Papierkorb-Symbol (**Template löschen**).
2. Lesen Sie die Rückfrage **Template löschen?** und wählen Sie **Löschen**.

Das Template und **alle seine Versionen** werden entfernt. Gespeicherte Eingaben und bisherige Protokolle bleiben
erhalten, der Verlauf bleibt also lesbar. Eingaben, die auf das Template zeigten, bleiben in der Liste; bearbeiten oder
löschen Sie sie. Ein Template mit derselben ID können Sie später wieder speichern. Integrierte und Standard-Templates
lassen sich nicht löschen.

<figure><img src="../../../../.gitbook/assets/testing-08-delete-dialog-de.png" alt="Rückfrage Template löschen"><figcaption><p>Rückfrage Template löschen.</p></figcaption></figure>

**Welche Vorlage passt zum Test?** · [Testlauf](../../../../practice/50-cases.md#set-8)
