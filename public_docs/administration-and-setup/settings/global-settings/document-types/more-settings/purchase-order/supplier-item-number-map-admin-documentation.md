# Lieferantenartikelnummer-Zuordnung - Admin-Dokumentation

## Übersicht

Die **Lieferantenartikelnummer-Zuordnung** ist eine Tabelle der Zuordnungen zwischen Ihren internen Artikelnummern und den Artikelnummern, die ein Lieferant für dasselbe Produkt verwendet. DocBits nutzt diese Zuordnungen beim Bestellabgleich, damit eine Rechnungszeile mit der Artikelnummer des Lieferanten der Bestellzeile mit Ihrer Artikelnummer zugeordnet werden kann. Als Administrator können Sie die Tabelle prüfen und fehlerhafte Zuordnungen löschen.

## Wo Sie die Tabelle finden

Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie auf der Karte des Dokumenttyps das Zahnradsymbol (**Weitere Einstellungen**) und scrollen Sie zur Karte **Lieferantenartikelnummer-Zuordnung** am Ende der Seite, unterhalb der Einstellungen zur Bestellung.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map-de.png" alt="Die Tabelle der Lieferantenartikelnummer-Zuordnung"><figcaption><p>Die Lieferantenartikelnummer-Zuordnung in den Dokumenttyp-Einstellungen.</p></figcaption></figure>

## Die Tabelle

| Spalte | Bedeutung |
| --- | --- |
| **Lieferanten-ID** | Kennung des Lieferanten. |
| **Artikelnummer** | Ihre interne Artikelnummer. |
| **Lieferantenartikelnummer** | Die Artikelnummer, die der Lieferant für dasselbe Produkt verwendet. |
| **Aktion** | Die Zuordnung löschen (Mülleimer-Symbol). |

Mit dem Suchfeld über der Tabelle (**Search by column**) finden Sie einen Eintrag über Lieferanten-ID, Artikelnummer oder Lieferantenartikelnummer.

## Eine fehlerhafte Zuordnung löschen

1. Suchen Sie den Eintrag mit dem Suchfeld.
2. Klicken Sie in der Spalte **Aktion** auf das Mülleimer-Symbol.
3. Bestätigen Sie die Rückfrage.

Die Tabelle lässt sich nicht direkt bearbeiten. Löschen Sie eine Zuordnung, wenn sie falsch ist, denn eine fehlerhafte Zuordnung kann dazu führen, dass Zeilen dem falschen Artikel zugeordnet werden. Prüfen Sie die Tabelle, nachdem ein Lieferant seine Artikelnummerierung geändert hat.

{% hint style="warning" %}
Das Löschen eines Eintrags kann in dieser Tabelle nicht rückgängig gemacht werden. Prüfen Sie Lieferanten-ID und beide Artikelnummern, bevor Sie bestätigen.
{% endhint %}

**Passende Anleitungen** · [Regeln für die Übereinstimmung von Bestellungen](purchase-order-matching-rules.md) · [Toleranzen und PO-Vergleich mit eindeutiger Referenz](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
