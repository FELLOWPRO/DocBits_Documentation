# PO Versandauftragseinstellung

## **Übersicht**

Der Abschnitt **PO Versandauftrag** bietet eine Aufschlüsselung des Liefer- und Rechnungsstatus für übereinstimmende Artikel der Bestellung. Er hilft, wenn eine Bestellung in mehreren Teilen geliefert und in Rechnung gestellt wird: Sie sehen je Artikel, wie viel versandt, wie viel in Rechnung gestellt und wie viel noch offen ist. Dieser Abschnitt erscheint im Bildschirm **Bestellungsabgleich**, wenn die Funktion aktiviert ist.

## **Aktivierung**

So aktivieren Sie diese Funktion:

1. Gehen Sie zu **Einstellungen** → **Module** → **Bestellung & Finanzen** (Seitenleistengruppe **Dokumentenverarbeitung**). Nur Administratoren können diese Seite öffnen.
2. Öffnen Sie die Karte **Bestellung** (*PO-Abgleich & Validierung*); sie ist geöffnet, wenn Sie die Seite aufrufen.
3.  Aktivieren Sie den Schalter **PO-Versandauftrag**. Er wird sofort gespeichert und gilt für die gesamte Organisation.

    <div align="left"><figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-de.png" alt="Die Seite Bestellung &amp; Finanzen mit der geöffneten Karte Bestellung; PO-Versandauftrag ist der dritte Schalter, unter PO-Dashboard." width="563"><figcaption><p>Einstellungen → Module → Bestellung &amp; Finanzen → Bestellung</p></figcaption></figure></div>

Der Schalter fügt dem Bildschirm Bestellungsabgleich nur das Panel **PO Shipment Order** hinzu; er ändert keine Daten und hat keine Auswirkung auf den Export. Das Panel braucht Lieferdaten aus Ihrem ERP und bleibt ohne sie leer. Dieselbe Karte enthält zwei verwandte Schalter, die unabhängig davon funktionieren: **PO-Dashboard** ergänzt das linke Menü um ein Dashboard für Bestellungen, und **Dashboard für Versandaufträge** ergänzt das linke Menü um ein Versandauftrags-Dashboard.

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

**Passende Anleitungen** · [Modul](README.md)
