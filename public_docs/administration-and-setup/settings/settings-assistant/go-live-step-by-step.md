---
description: >-
  Einen Dokumenttyp live nehmen: Einrichtung prüfen, einen Testbeleg durch
  DocBits verfolgen und bestätigen, dass er im ERP angekommen ist.
---

# Schritt für Schritt live gehen

Bevor ein Dokumenttyp live geht, zählt eine Frage: Kommt ein Beleg wirklich im ERP an? Der Einstellungs-Assistent prüft Ihre Einrichtung, verfolgt einen Testbeleg durch DocBits und lässt Sie die Ankunft bestätigen.

## Bevor Sie beginnen

* Sie sind Administrator Ihrer Organisation.
* Der Dokumenttyp ist aktiv.
* Sie haben einen Testbeleg, den Sie danach im ERP löschen können.

{% hint style="warning" %}
Der Testbeleg wird wirklich an die aktiven Ziele des Dokumenttyps exportiert.
{% endhint %}

## Go-live öffnen

Öffnen Sie den Einstellungs-Assistenten und geben Sie `/golive` ein. Oder fragen Sie zum Beispiel „Was fehlt noch, bevor wir live gehen können?“ und klicken Sie auf **Schritt für Schritt live gehen**.

Der Assistent zeigt sechs Schritte. Sie können jederzeit unterbrechen. Alle Administratoren der Organisation sehen denselben Stand.

## Beispiel: Rechnungen live nehmen

### 1. Einrichtung prüfen

Wählen Sie den Dokumenttyp **Rechnung**. Die ersten vier Schritte prüft der Assistent selbst:

| Schritt | Was geprüft wird |
|---|---|
| **Dokumenttyp mit Feldern** | Der Dokumenttyp ist aktiv und hat Felder. |
| **Importweg** | Ein Postfach oder eine FTP-Verbindung funktioniert. Dieser Schritt ist optional, weil Sie Belege auch hochladen können. |
| **ERP-Verbindung** | Der letzte Test der Infor-Verbindung. Der Schritt ist nicht nötig, wenn kein Export sie nutzt. |
| **Export** | Mindestens ein Export ist aktiv und hat die nötigen Dateien. |

Wenn etwas fehlt, klicken Sie in diesem Schritt auf **Einstellungen öffnen**.

### 2. Testbeleg verfolgen

Laden Sie einen Testbeleg hoch oder wählen Sie einen der letzten Belege. Der Assistent zeigt, wo er ist: wird gelesen, wartet auf eine Person, ist auf dem Weg zum Ziel oder wurde exportiert. Klicken Sie auf **Erneut prüfen**, um den aktuellen Stand zu sehen.

Wenn der Beleg auf eine Person wartet, klicken Sie auf **Beleg öffnen**, prüfen Sie die Werte und geben Sie ihn frei.

<figure><img src="../../../.gitbook/assets/flow-golive-document-20261224-de.png" alt="Go-live mit den sechs Schritten für den Dokumenttyp Rechnung, der Testbeleg wartet auf eine Person"><figcaption><p>Die Einrichtung ist geprüft, der Testbeleg wartet auf eine Person.</p></figcaption></figure>

Wenn der Beleg stehen bleibt, nennt der Assistent den Grund, zum Beispiel ein leeres Pflichtfeld oder einen fehlgeschlagenen Export. Für fehlgeschlagene Exporte siehe [Fehlgeschlagene Exporte retten](rescue-failed-exports.md).

### 3. Ankunft im ERP bestätigen

DocBits weiß, was es gesendet hat, aber nicht, was das ERP gebucht hat. Suchen Sie den Beleg im ERP, tragen Sie auf Wunsch seine Nummer ein und klicken Sie auf **Ja, er ist im ERP**.

<figure><img src="../../../.gitbook/assets/flow-golive-finished-20261224-de.png" alt="Alle Schritte sind erledigt, die erste Rechnung ist mit der Nummer 4500012345 im ERP angekommen"><figcaption><p>Die erste Rechnung ist angekommen. Rechnungen können live gehen.</p></figcaption></figure>

Wenn der Beleg nicht im ERP ist, beheben Sie die Ursache dort oder in den Exporteinstellungen. Laden Sie dann in Schritt 5 einen anderen Testbeleg hoch oder wählen Sie einen aus.

Wenn Sie den falschen Beleg bestätigt haben, klicken Sie auf **Bestätigung zurücknehmen**.

## Wenn der Beleg nicht weiterkommt

| Was Sie sehen | Was zu tun ist |
|---|---|
| Seit mehr als 15 Minuten ist nichts passiert | Öffnen Sie den Beleg oder starten Sie ihn im Dashboard neu. |
| DocBits hat einen anderen Dokumenttyp zugeordnet | Wählen Sie einen Beleg vom richtigen Typ. |
| Für diesen Beleg wurde kein aktives Exportziel gefunden | Prüfen Sie, ob der Export des Dokumenttyps aktiv ist. |

## Verwandte Seiten

* [Fehlgeschlagene Exporte retten](rescue-failed-exports.md)
* [Einstellungs-Assistent: Was der Chat kann](settings-assistant-chat.md)
