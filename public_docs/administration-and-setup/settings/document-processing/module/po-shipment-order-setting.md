# PO Versandauftragseinstellung

## **Übersicht**

Der Abschnitt **PO Versandauftrag** bietet eine Aufschlüsselung des Liefer- und Rechnungsstatus für übereinstimmende Artikel der Bestellung. Er hilft, wenn eine Bestellung in mehreren Teilen geliefert und in Rechnung gestellt wird: Sie sehen je Artikel, wie viel versandt, wie viel in Rechnung gestellt und wie viel noch offen ist. Dieser Abschnitt erscheint im Bildschirm **Bestellungsabgleich**, wenn die Funktion aktiviert ist.

## **Aktivierung**

Um diese Funktion zu aktivieren:

1. Gehe zu **Einstellungen** → **Dokumentenverarbeitung** → **Module** (Seitenleistengruppe **Dokumentenverarbeitung**).
2. Öffne den Abschnitt **Bestellung** (*PO-Abgleich & Validierung*).
3.  Aktiviere die Option **PO-Versandauftrag**.

    <div align="left"><figure><img src="../../../../.gitbook/assets/po-shipment-order-module-setting-de.png" alt="Abschnitt Bestellung unter Einstellungen → Dokumentenverarbeitung → Module mit dem Schalter PO-Versandauftrag" width="563"><figcaption><p>Einstellungen → Dokumentenverarbeitung → Module → Bestellung</p></figcaption></figure></div>

Derselbe Abschnitt enthält zwei weitere Schalter: **PO-Dashboard** ergänzt die Navigation um ein Dashboard für Bestellungen, und **Dashboard für Versandaufträge** ergänzt ein Versandauftrags-Dashboard, das eingehende Lieferungen je Bestellposition auflistet.

## **Wo es erscheint**

Nach der Aktivierung wird der Abschnitt PO-Versandauftrag im Interface für den Bestellungsabgleich sichtbar.

<figure><img src="../../../../.gitbook/assets/PO-Shipment-Order-1.jpg" alt="PO-Versandauftrag-Tabelle mit versandter, in Rechnung gestellter und offener Menge, einem Fortschrittsbalken mit 76 Prozent und dem Lieferdatum"><figcaption><p>Die Tabelle PO-Versandauftrag im Bildschirm Bestellungsabgleich.</p></figcaption></figure>

### **PO** Versandauftrag **– Feldbeschreibungen**

* **Artikel-ID** Identifiziert den spezifischen Artikel in der Bestellung.
* **Liefernummer** Referenznummer für die Sendung oder Lieferung.
* **Versandte Menge** Menge, die geliefert oder erhalten wurde.
* **In Rechnung gestellte Menge** Menge, die bereits in Rechnung gestellt wurde.
* **Offene Rechnungsmenge** Menge, die noch für die Rechnungsstellung offen ist (berechnet als _Versandte Menge - In Rechnung gestellte Menge_).
* **Fortschrittsbalken und Prozentsatz**
  * Zeigt an, wie viel der versandten Menge mit Rechnungen übereinstimmt.
  * Beginnt bei 0% für neue Bestellungen.
  * Wird kumulativ über mehrere Rechnungen aktualisiert.
  * Spiegelt den Gesamtfortschritt von in Rechnung gestellten vs. versandten Artikeln wider.
* **Zugesagtes Lieferdatum** Das erwartete Lieferdatum für den Bestellungsartikel.
*   **Verspätungsindikator**

    Zeigt die Anzahl der Tage an, um die die Lieferung verspätet ist, basierend auf dem **Zugesagten Lieferdatum**.
