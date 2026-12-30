---
description: >-
  Sehen, warum Belege nicht exportiert wurden, die Ursache einmal beheben und
  die Belege erneut senden, ohne einen doppelt zu senden.
---

# Fehlgeschlagene Exporte retten

Wenn sich ein Exportziel ändert oder nicht erreichbar ist, scheitern viele Belege aus demselben Grund. Der Einstellungs-Assistent fasst sie nach Ursache zusammen, sodass Sie die Ursache nur einmal beheben. Danach senden Sie zuerst einen Beleg als Test und erst dann die übrigen.

## Bevor Sie beginnen

* Sie sind Administrator Ihrer Organisation.
* Sie können Belege in Ihrem ERP nachschlagen. Bei manchen Ursachen weiß nur das ERP, ob ein Beleg angekommen ist.

## Export-Retter öffnen

Öffnen Sie den Einstellungs-Assistenten und geben Sie `/export` ein. Oder fragen Sie zum Beispiel „Warum sind meine Exporte letzte Nacht fehlgeschlagen?“ und klicken Sie unter der Antwort auf **Fehlgeschlagene Exporte retten**.

## Beispiel: Die Adresse des Ziels ist falsch

Bei einer Demofirma wurden 12 Rechnungen nicht an das Ziel _ERP invoices_ exportiert.

### 1. Ursachen ansehen

Der Assistent zeigt die fehlgeschlagenen Exporte im Zeitraum **Seit gestern Abend**. Sie können auf die letzten 24 Stunden oder die letzten 7 Tage umschalten. Im Beispiel haben alle 12 Rechnungen dieselbe Ursache: **Das Ziel wurde nicht gefunden**. Darunter steht die Meldung des Ziels.

<figure><img src="../../../.gitbook/assets/flow-rescue-causes-20261224-de.png" alt="Export-Retter mit 12 nicht exportierten Belegen und einer Ursache: Das Ziel wurde nicht gefunden"><figcaption><p>Zwölf Belege, eine Ursache.</p></figcaption></figure>

### 2. Ursache beheben

Klicken Sie auf **Diese Ursache ansehen**. Der Assistent sagt Ihnen, was Sie prüfen sollen. Hier ist es die Adresse des Ziels: Klicken Sie auf **Exporteinstellungen öffnen**, korrigieren Sie die Adresse und speichern Sie.

<figure><img src="../../../.gitbook/assets/flow-rescue-cause-20261224-de.png" alt="Details zur Ursache mit dem Rat, die Adresse zu prüfen, der Schaltfläche Exporteinstellungen öffnen und der Liste der Belege"><figcaption><p>Der Rat hängt von der Ursache ab.</p></figcaption></figure>

### 3. Einen Beleg als Test senden

Klicken Sie auf **Liste vorbereiten** und dann auf **Einen Beleg als Test senden**. Die anderen Belege warten. Wenn der Testbeleg scheitert, wurde sonst nichts gesendet.

<figure><img src="../../../.gitbook/assets/flow-rescue-test-20261224-de.png" alt="Liste nach dem Test: Belege sind gesendet, die übrigen warten"><figcaption><p>Der Test ist gesendet, die übrigen Belege warten.</p></figcaption></figure>

### 4. Die übrigen Belege senden

Klicken Sie auf **Restliche … senden**. Sie sehen das Ergebnis je Beleg und können jederzeit anhalten. Nach drei Fehlern hintereinander stoppt der Assistent von selbst. Wenn alle Belege gesendet sind, lesen Sie **Fertig. Es wartet nichts mehr.**

## Warum Sie bei manchen Belegen im ERP nachsehen müssen

Wenn das Ziel einen Beleg eindeutig abgelehnt hat, ist nichts angekommen und der Beleg kann erneut gesendet werden. In allen anderen Fällen kann ein Teil oder der ganze Beleg schon im ERP sein. Erneutes Senden könnte ihn doppelt buchen.

Der Assistent hält diese Belege zurück. Schlagen Sie jeden im ERP nach und setzen Sie den Haken bei **… ist nicht im ERP** nur, wenn er wirklich fehlt.

{% hint style="warning" %}
Setzen Sie den Haken nie bei einem Beleg, den Sie nicht nachgeschlagen haben. DocBits weiß, was es gesendet hat, aber nicht, was das ERP gebucht hat.
{% endhint %}

## Die Ursachen

| Ursache | Was zu tun ist |
|---|---|
| **Das Ziel hat die Daten abgelehnt** | Lesen Sie die Meldung und korrigieren Sie die Zuordnung oder das Feld im Beleg. |
| **Anmeldung am Ziel fehlgeschlagen** | Erneuern Sie die Zugangsdaten in den Exporteinstellungen. |
| **Das Ziel wurde nicht gefunden** | Prüfen Sie Adresse oder Ordner in den Exporteinstellungen. |
| **Der Beleg ist möglicherweise schon im ERP** | Suchen Sie ihn im ERP. Wenn er dort ist, senden Sie ihn nicht erneut. |
| **Das Ziel hat nicht geantwortet** | Der Beleg kann angekommen sein. Sehen Sie zuerst im ERP nach. |
| **Das ERP hat einen Fehler gemeldet** | Ein Teil kann gebucht sein. Sehen Sie zuerst im ERP nach. |

## Gut zu wissen

* Eine Liste fasst bis zu 200 Belege. Laden Sie die Ursachen danach für die übrigen neu.
* Eine vorbereitete Liste gilt zwei Stunden.
* Ein Beleg, der inzwischen exportiert oder geändert wurde, wird übersprungen.

## Verwandte Seiten

* [Einstellungs-Assistent: Was der Chat kann](settings-assistant-chat.md)
* [Schritt für Schritt live gehen](go-live-step-by-step.md)
