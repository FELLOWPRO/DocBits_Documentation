# Bestellung

## Übersicht

Die Einstellung **Bestellung** aktiviert den Abschnitt [**Bestellabgleich**](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md), der nach der Dokumentvalidierung erreichbar wird.

{% hint style="warning" %}
Für den Dokumenttyp **Rechnung** müssen alle folgenden Bedingungen erfüllt sein, bevor der Abgleichsabschnitt verfügbar ist:

* Die Einstellung **Bestellung** ist eingeschaltet (wie auf dieser Seite beschrieben).
* Die Rechnung ist vom Typ **Purchase Invoice**.
* Eine **Extracted Table** ist vorhanden.
{% endhint %}

## Aktivierungsschritte <a href="#activation-steps" id="activation-steps"></a>

1. Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Suchen Sie die Karte des Dokumenttyps und klicken Sie auf das Zahnradsymbol (**Weitere Einstellungen**).
3. Öffnen Sie den Abschnitt **Bestellung** und schalten Sie **Bestellung** ein.

<figure><img src="../../../../../../.gitbook/assets/po-settings-purchase-order-de-20261031.png" alt="Weitere Einstellungen des Dokumenttyps Rechnung mit geöffnetem Abschnitt Bestellung"><figcaption><p>Der Abschnitt <strong>Bestellung</strong> in den <strong>Weiteren Einstellungen</strong>. Der erste Schalter aktiviert den Bestellabgleich für den Dokumenttyp, die Schalter darunter verfeinern ihn.</p></figcaption></figure>

## **Funktionalität**

Sobald die Einstellung eingeschaltet ist, steht der Abschnitt [**Bestellabgleich**](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) nach der Dokumentvalidierung zur Verfügung.

### Welche Menge abgeglichen wird

Welche Menge der Bestellung der Abgleich heranzieht, hängt von **PO-Match serverseitig** ab. Ist die Option ausgeschaltet, gleicht DocBits mit seinem eingebauten Matcher ab. Ist sie eingeschaltet, läuft der Abgleich mit den Abgleichsregeln des Dokumenttyps.

* **PO-Match serverseitig aus** – neben dem Schalter **Bestellung** steht eine Auswahlliste **Match quantity**. Wählen Sie **Quantity**, **Received Quantity** oder **Received Delivery Open Quantity**. DocBits gleicht mit dem eingebauten Matcher ab und vergleicht die gewählte Menge.
* **PO-Match serverseitig ein** – der Abgleich läuft mit dem Regelwerk des Dokumenttyps, und **Match quantity** ist Teil dieser Regeln. Die Kopfzeile des Abschnitts zeigt dann den Link **Configure PO matching rules**, der die Regeln öffnet. Siehe [Regeln für die Übereinstimmung von Bestellungen](purchase-order-matching-rules.md).

### Nur abgleichbare PO-Zeilen

Der Schalter **Matchable PO lines only** lädt nur die Bestellzeilen, die noch abgeglichen werden können. Benutzer können auf dem Bildschirm für den Bestellabgleich alle Zeilen anzeigen. Der Schalter erscheint, wenn **Bestellung** und **PO-Match serverseitig** eingeschaltet sind. Er hat keine Wirkung, solange **Export nicht übereinstimmender PO-Zeilen** oder **Allow pre-payment before goods receipt** eingeschaltet ist, weil diese jede Bestellzeile benötigen; die Einstellungsseite zeigt in diesem Fall einen Hinweis.

### Vorauszahlung vor Wareneingang

Manche Rechnungen kommen vor der Ware. Um eine solche Rechnung gegen die bestellte statt gegen die empfangene Menge abzugleichen, schalten Sie **Allow pre-payment before goods receipt** im selben Abschnitt ein.

Der Schalter erscheint nur, wenn alle drei Bedingungen erfüllt sind:

* der Dokumenttyp ist **Rechnung**,
* **Bestellung** ist eingeschaltet,
* und die abgeglichene Menge ist **Received Quantity**.

Ändern Sie die abgeglichene Menge auf einen anderen Wert, verschwindet der Schalter aus den Einstellungen. Auf dem [Bildschirm für den Bestellabgleich](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) erscheint dann **Match as pre-payment** unterhalb von **Use Lines Net Amount for Matched Total**, mit dem Hinweis *Match on ordered quantity instead of received quantity*. Der Schalter ist ausgegraut und mit einer Notiz versehen, wenn der Lieferant im ERP nicht vor dem Wareneingang abgerechnet werden darf.

Solange der Schalter eingeschaltet ist, liest der Bildschirm für manuelle Verknüpfungen und für die abgeglichene Summe die bestellte Menge, nicht die empfangene. Die Auswahl wird am Dokument gespeichert und **Auto Match** läuft erneut; schlägt dieser Abgleich fehl, kehrt die Auswahl auf ihren vorherigen Wert zurück.
