---
description: Stammdaten, mit denen DocBits Dokumente validiert, durchsuchen, importieren und pflegen und festlegen, wie lange abgeschlossene Bestellungen aufbewahrt werden.
---

# Stammdaten-Lookup

Der **Stammdaten-Lookup** (Seitenleiste: **Stammdaten**) ist der Ort, an dem Sie die Referenzdaten einsehen und pflegen, mit denen DocBits extrahierte Dokumentwerte vergleicht: Lieferanten, Bestellungen, Wareneingänge und Ihre eigenen Listen. Nur mit sauberen Stammdaten arbeiten Bestellabgleich, Lieferantenvalidierung und automatische Feldergänzung zuverlässig. Sie öffnen ihn über **Einstellungen → Dokumentenverarbeitung → Stammdaten** (Seitenleistengruppe **Dokumentenverarbeitung**). Die Seite steht nur Administratoren zur Verfügung.

<figure><img src="../../../.gitbook/assets/site-extra-master-data-overview-de.png" alt="Deutsche Stammdatenansicht mit Datenquellen und Lieferantentabelle, Werte ausgeblendet. Spaltenbezeichnungen der Datenquelle wie Address und Custom Field bleiben im Bild englisch."><figcaption><p>Deutsche Stammdatenansicht mit Datenquellen und Lieferantentabelle, Werte ausgeblendet. Spaltenbezeichnungen der Datenquelle wie Address und Custom Field bleiben im Bild englisch.</p></figcaption></figure>

Verwandte Seiten im selben Menü: [Wertelisten](list-of-values.md) und [Regelverwaltung](rule-manager/README.md).

## Datenquellen

Das linke Panel gruppiert Ihre Stammdaten in vier Kategorien. Jede Gruppe enthält je Stammdatentyp eine Tabelle.

| Quelle | Inhalt | Was Sie tun können |
|--------|--------|--------------------|
| **BOD Input data** | Daten, die Sie aus Ihrem ERP als BOD-Nachrichten erhalten: Supplier, Supplier Accounts, Purchase Order, Purchase Order Header, Purchase_order_address, Receive Delivery und Receive Delivery Lines. | Durchsuchen und suchen. Der Inhalt wird durch den BOD-Import gefüllt, siehe [Stammdaten importieren](../../../infor-integration-and-configuration/importing-customer-master-data/README.md). |
| **ERP API Data** | Daten aus Ihren eigenen API-Endpunkten ([Benutzerdefinierte Stammdaten](../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)). | Das Zahnradsymbol erscheint nur, wenn das Modul **Custom Master Data** aktiv ist (**Einstellungen → Dokumentenverarbeitung → Modul → Document Integration**). Es öffnet den Dialog **Custom Master Data** mit **Create Template** und **Create Endpoint**. |
| **Imported** | Tabellen, die Sie selbst als CSV-Dateien hochladen. | Klicken Sie auf **+**, um den Dialog **Upload CSV** zu öffnen (siehe unten). |
| **DocBits Master Data** | In DocBits selbst gepflegte Stammdaten, zum Beispiel Supplier_item_number_mapping_2 und Customer_item_alias. | Durchsuchen und suchen. |

## Datentabelle

Wenn Sie eine Tabelle auswählen, öffnet sie sich rechts. Tabs lassen sich schließen und per Drag-and-drop neu anordnen.

* **Search by column** und **Search String** – wählen Sie eine Spalte (die Liste enthält jede Spalte der Tabelle) und geben Sie den gesuchten Text ein. So finden Sie auch die genauen Spaltennamen einer Tabelle.
* **Spaltenköpfe** – sortieren Sie mit den Pfeilen; das Spaltenmenü bietet weitere Optionen.
* **Seitennavigation** – Schaltflächen für erste, vorherige, nächste und letzte Seite.
* **Actions** – Menü mit vier Einträgen:
  * **Download as CSV** – exportiert die Tabelle.
  * **Update alias** – wählen Sie eine Tabelle (**Select Table**) und geben Sie einen **Alias** ein, einen Anzeigenamen, an dem Benutzer die Tabelle erkennen.
  * **Hide Empty Columns** – blendet Spalten ohne Werte aus, sodass breite Tabellen übersichtlicher werden.
  * **Update custom column label** – gibt den generischen Spalten (zum Beispiel Custom Field 1 / `custom_field_1`) eine aussagekräftige Überschrift. Das ändert nur die angezeigte Bezeichnung, nicht die Daten.

## CSV-Datei hochladen

Mit **+** neben **Imported** laden Sie eine eigene Tabelle hoch.

| Feld | Bedeutung | Standard |
|------|-----------|----------|
| **Data Type** | Die Tabelle, in die die Daten geladen werden. | – |
| **File** | Die hochzuladende CSV-Datei. | – |
| **Delimiter** | Zeichen, das die Spalten in der Datei trennt (`;` oder `,`). Wählen Sie das Zeichen, das Ihre Datei verwendet, sonst werden die Spalten nicht korrekt getrennt. | `;` |
| **On Conflict** | Was passiert, wenn bereits eine Zeile mit derselben ID existiert. **REPLACE** überschreibt die vorhandene Zeile; **IGNORE** behält die vorhandene Zeile und fügt nur neue hinzu. | REPLACE |
| **Replace All** | Löscht vor dem Upload die vorhandenen Daten der Tabelle, sodass die Tabelle danach genau den Dateiinhalt enthält. Verwenden Sie dies nur für vollständige Aktualisierungen; die alten Daten lassen sich nicht wiederherstellen. | Aus |
| **Auto Generate Id** | Lässt DocBits die Zeilen-IDs erzeugen, statt sie aus der Datei zu lesen. | Aus |

## Einstellungen

Klicken Sie unten links im Datenquellen-Panel auf **Settings** (Zahnradsymbol). Es gibt keine Schaltfläche zum Speichern: Jede Änderung wird sofort gespeichert.

<figure><img src="../../../.gitbook/assets/site-extra-master-data-settings-de.png" alt="Deutsche Einstellungen für die Synchronisierung mehrerer Lieferantenkonten und die Aufbewahrung von Bestellungen."><figcaption><p>Deutsche Einstellungen für die Synchronisierung mehrerer Lieferantenkonten und die Aufbewahrung von Bestellungen.</p></figcaption></figure>

### Supplier BOD

**Allow Multiple Supplier Accounts Sync** – steuert, was passiert, wenn ein Lieferanten-BOD mehrere `<FinancialParty>`-Elemente enthält (typischerweise, weil der Lieferant mehrere IBANs oder Bankkonten hat).

* **Aktiviert**: Alle `<FinancialParty>`-Einträge werden gespeichert, sodass für den Lieferanten mehrere finanzielle Attribute abgelegt werden können.
* **Deaktiviert** (Standard): Nur das zuletzt gefundene `<FinancialParty>`-Element wird gespeichert; frühere (zum Beispiel zusätzliche IBANs) werden ignoriert.

Die Einstellung gilt für BODs, die nach der Änderung importiert werden. Aktivieren Sie sie nur, wenn Sie gegen mehrere Bankkonten je Lieferant validieren.

### Purchase Order Deletion Assistant

**Delete Purchase Order After** – hält Ihre Bestelldaten klein, indem alte, abgeschlossene Bestellungen automatisch entfernt werden.

* **Optionen**: 3 Monate, 6 Monate, 1, 2, 3, 4 oder 5 Jahre (in manchen Versionen werden die ersten beiden als 90T und 180T angezeigt).
* **Standard**: 6 Monate. Das gilt auch für Organisationen, die die Einstellung nie geändert haben.
* **Was gelöscht wird**: Bestellungen (und ihre Positionen) mit dem Status *closed*, sobald die letzte Änderung an der Bestellung länger zurückliegt als der gewählte Zeitraum. Offene Bestellungen werden nie gelöscht.
* **Wann**: Die Prüfung läuft automatisch alle 12 Stunden.
* **Auswirkung**: Die Löschung ist dauerhaft; gelöschte Bestellungen lassen sich nicht wiederherstellen und stehen für den Bestellabgleich nicht mehr zur Verfügung.

{% hint style="warning" %}
Wählen Sie einen Zeitraum, der länger ist als die Zeit, in der Rechnungen zu einer Bestellung noch eintreffen können. Trifft eine Rechnung ein, nachdem ihre abgeschlossene Bestellung gelöscht wurde, kann DocBits sie dieser Bestellung nicht zuordnen.
{% endhint %}

## Video-Tutorials

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/de.mp4" %}
Stammdatenquellen, Wertelisten und Stammdaten-Einstellungen in DocBits
{% endembed %}

{% embed url="https://youtu.be/hn_bkeUMxJg" %}
Video-Tutorial zum Stammdaten-Lookup
{% endembed %}
