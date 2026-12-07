# PO-Stückpreis berechnen

## **Übersicht**

Normalerweise vergleicht DocBits den Rechnungspreis mit dem Stückpreis, der mit der Bestellung geliefert wird. Mit dieser Einstellung berechnet DocBits stattdessen den Stückpreis jeder Bestellposition aus dem Nettobetrag und der Menge der Position. Das ist nützlich, wenn der Stückpreis in der Bestellung (in Infor ERP / SAP) vom Preis auf der Rechnung abweicht, zum Beispiel weil in der Bestellung ein Rabatt auf den Stückpreis angewendet wird, während die Rechnung den Rabatt auf den Nettobetrag anwendet.

## **Aktivierungsschritte**

1.  Navigieren Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.

2.  Wählen Sie den gewünschten Dokumenttyp und klicken Sie auf **Weitere Einstellungen**.

    <figure><img src="../../../../../../.gitbook/assets/site-extra-document-types-de.png" alt="Deutsche Dokumenttypenübersicht. Über das Zahnrad des gewünschten Dokumenttyps öffnen Sie dessen Einstellungen."><figcaption><p>Über das Zahnrad des gewünschten Dokumenttyps öffnen Sie dessen Einstellungen.</p></figcaption></figure>
3.  Aktivieren Sie im Abschnitt **Bestellung** die Option **Berechnung des PO-Einzelpreises**.

    <figure><img src="../../../../../../.gitbook/assets/site-complete-invoice-po-settings-de.png" alt="Oberer Bereich der deutschen Bestelleinstellungen mit Abgleichsoptionen, Einzelpreisberechnung und Toleranzen."><figcaption><p>Die Option <strong>Berechnung des PO-Einzelpreises</strong> im Abschnitt Bestellung.</p></figcaption></figure>

## Wie der Preis berechnet wird

Sobald die Einstellung aktiviert ist, wird der Stückpreis einer Bestellposition wie folgt berechnet:

**`Stückpreis = Positionsbetrag ÷ Menge × Stückpreis pro`**

wobei der **Positionsbetrag** folgendermaßen gewählt wird:

| Die Bestellposition enthält | Verwendeter Positionsbetrag |
| --- | --- |
| einen **Nettobetrag**, der größer als 0 und nicht größer als der Positionsgesamtbetrag ist | der Nettobetrag |
| keinen Nettobetrag oder einen Nettobetrag über dem Positionsgesamtbetrag | der **Gesamtbetrag** der Position |
| keinen positiven Betrag oder keine positive Menge | es wird nichts berechnet, der PO-Preis bleibt |

Warum der Nettobetrag zuerst kommt: Das ERP sendet den Netto-Positionsbetrag und führt **Steuern und Gebühren zusätzlich** im Positionsgesamtbetrag. Die Division eines steuerpflichtigen Gesamtbetrags durch die Menge ergibt einen Brutto-Stückpreis, und jede netto bepreiste Rechnung erscheint dann als _Stückpreis zu niedrig abgeglichen_, obwohl sie korrekt ist. Das Rechenbeispiel unten zeigt den Unterschied.

Ein Nettobetrag, der **größer** als der Positionsgesamtbetrag ist, kann kein Nettobetrag sein; in diesem Fall wird daher der Gesamtbetrag verwendet.

**Stückpreis pro** ist die Menge, auf die sich der Preis bezieht, zum Beispiel 100, wenn ein Preis je 100 Stück angegeben ist. Ein Wert von 0 oder ein leerer Wert zählt als 1.

{% hint style="info" %}
Der berechnete Preis wird mit den Bestelldaten im Dokument gespeichert und **bei jedem Abgleich des Dokuments neu berechnet** (automatischer PO-Abgleich, manueller Abgleich, Abgleich beim Speichern). Ein Dokument, das vor der Änderung der Einstellung abgeglichen wurde, übernimmt daher den neuen Preis beim nächsten Abgleich; ein Neuladen der Bestellung ist nicht erforderlich.
{% endhint %}

## Rechenbeispiel

Eine Bestellposition mit Menge 9, Nettobetrag 879,84 und einem Positionsgesamtbetrag von 954,63 (inklusive 8,5 % Steuer), Stückpreis pro = 1:

| Grundlage | Rechnung | Stückpreis |
| --- | --- | --- |
| Netto-Positionsbetrag | 879,84 ÷ 9 × 1 | 97,76 |
| Gesamtbetrag einschließlich 8,5 % Steuer | 954,63 ÷ 9 × 1 | 106,07 |

Ein Vergleich mit einer netto bepreisten Rechnung benötigt in diesem Beispiel den Netto-Stückpreis von 97,76.

## Verwandte Einstellungen

* [Regeln für die Übereinstimmung von Bestellungen](purchase-order-matching-rules.md) – die Regeln vergleichen den **effektiven** Stückpreis, der bei aktivierter Einstellung dieser berechnete Preis ist.
* [Einstellungen zur Toleranz von Bestellungen](purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) – wie stark der Rechnungspreis vom berechneten Preis abweichen darf.
