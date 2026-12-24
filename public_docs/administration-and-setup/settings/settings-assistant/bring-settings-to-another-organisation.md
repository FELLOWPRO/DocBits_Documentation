---
description: >-
  Dokumenttypen, Feldeinstellungen und Regeln aus einer Testorganisation in eine
  andere übertragen, mit Vergleich, Probelauf und Bericht.
---

# Einstellungen in eine andere Organisation übertragen

Sie haben alles in einer Testorganisation eingerichtet und getestet. Der Einstellungs-Assistent nimmt diese Einstellungen in einer Datei mit, vergleicht sie mit der Zielorganisation und überträgt nur, was Sie auswählen.

## Bevor Sie beginnen

* Sie sind in beiden Organisationen Administrator.

## Was übertragen wird

| Wird übertragen | Wird nicht übertragen |
|---|---|
| Dokumenttypen | Zugangsdaten und Exportziele |
| Einstellungen vorhandener Felder und Tabellenspalten | Neue Felder und neue Tabellenspalten |
| Regeln und ob Regeln ein- oder ausgeschaltet sind | Benutzer, Gruppen und Single Sign-on |
| | Belege und Layoutvorlagen |
| | Lookup-Einstellungen und Einstellungen für einzelne Lieferanten |
| | Löschungen: Was in der Quelle fehlt, bleibt im Ziel erhalten |

## Beispiel: von der Testorganisation in die Live-Organisation

### 1. Datei herunterladen

Öffnen Sie in der Testorganisation den Einstellungs-Assistenten, geben Sie `/transport` ein und klicken Sie auf **Datei herunterladen**. Die erste Zeile zeigt, wo Sie sind.

<figure><img src="../../../.gitbook/assets/flow-transport-source-20261224-de.png" alt="Transport in Muster GmbH Test mit der Schaltfläche Datei herunterladen"><figcaption><p>Die Quellorganisation.</p></figcaption></figure>

### 2. Richtung prüfen

Wechseln Sie in die Zielorganisation, öffnen Sie dieselbe Seite und klicken Sie auf **Transportdatei wählen**. Der Assistent zeigt Quelle und Ziel. Klicken Sie auf **Ja, vergleichen**, wenn die Richtung stimmt.

<figure><img src="../../../.gitbook/assets/flow-transport-direction-20261224-de.png" alt="Frage, ob die Richtung stimmt, von Muster GmbH Test nach Muster GmbH Live"><figcaption><p>Vor Ihrer Bestätigung ändert sich nichts.</p></figcaption></figure>

### 3. Unterschiede auswählen

Die Liste zeigt nur, was sich unterscheidet. **Neu** gibt es im Ziel noch nicht, **Geändert** hat andere Werte, und **Hier neuer** wurde im Ziel später geändert als in der Quelle. **Hier neuer** ist nicht angehakt, damit nichts Neueres versehentlich überschrieben wird. Öffnen Sie einen Eintrag, um die Werte zu vergleichen.

Haken Sie an, was Sie übertragen möchten, bis zu 200 Einträge auf einmal. Wenn ein Eintrag nur für Tests da ist, wählen Sie **Nur Testdaten**, dann wird er weggelassen. Ein Eintrag, der nicht übertragen werden kann, nennt den Grund, zum Beispiel dass ein Feld im Ziel nicht existiert.

<figure><img src="../../../.gitbook/assets/flow-transport-differences-20261224-de.png" alt="Unterschiede zwischen beiden Organisationen mit dem Zustand jeder Einstellung"><figcaption><p>Die Unterschiede zwischen beiden Organisationen.</p></figcaption></figure>

### 4. Probelauf starten

Klicken Sie auf **Probelauf starten**. Der Assistent listet auf, was angelegt und geändert wird. Er warnt Sie, wenn etwas Neueres überschrieben wird, wenn im Ziel bereits vorhandene Regeln dadurch starten oder wenn eine übertragene Regel nicht wirkt, weil Regeln dort ausgeschaltet sind.

<figure><img src="../../../.gitbook/assets/flow-transport-dry-run-20261224-de.png" alt="Ergebnis des Probelaufs mit den Einstellungen, die angelegt und geändert werden"><figcaption><p>Der Probelauf ändert nichts.</p></figcaption></figure>

### 5. Übertragen

Klicken Sie auf **Jetzt übertragen**. In der Produktion bestätigen Sie zuerst die Zielorganisation. Der Assistent liest jede Einstellung zurück und zeigt, wie viele richtig sind.

<figure><img src="../../../.gitbook/assets/flow-transport-result-20261224-de.png" alt="Fertige Übertragung mit der Zahl der zurückgelesenen Einstellungen und den Schaltflächen Übertragung rückgängig machen und Bericht (PDF)"><figcaption><p>Die Übertragung mit ihrem Bericht.</p></figcaption></figure>

**Bericht (PDF)** enthält Quelle, Ziel, Datum, Entscheidungen und Ergebnisse, zum Beispiel für Ihre Änderungsdokumentation.

## Eine Übertragung zurücknehmen

Klicken Sie auf **Übertragung rückgängig machen**. Eine Einstellung, die seitdem jemand geändert hat, bleibt erhalten, und der Assistent nennt sie.

## Verwandte Seiten

* [Einstellungs-Assistent: Was der Chat kann](settings-assistant-chat.md)
