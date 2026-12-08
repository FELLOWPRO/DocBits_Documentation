---
description: Stammdaten, mit denen DocBits Dokumente validiert, durchsuchen, importieren und pflegen und festlegen, wie lange abgeschlossene Bestellungen aufbewahrt werden.
---

# Stammdaten-Lookup

Der **Stammdaten-Lookup** (Seitenleiste: **Stammdaten**) ist der Ort, an dem Sie die Referenzdaten einsehen und pflegen, mit denen DocBits extrahierte Dokumentwerte vergleicht: Lieferanten, Bestellungen, Wareneingänge und Ihre eigenen Listen. Nur mit sauberen Stammdaten arbeiten Bestellabgleich, Lieferantenvalidierung und automatische Feldergänzung zuverlässig. Sie öffnen ihn über **Einstellungen → Dokumentenverarbeitung → Stammdaten** (Seitenleistengruppe **Dokumentenverarbeitung**). Die Seite steht nur Administratoren zur Verfügung.

<figure><img src="../../../.gitbook/assets/master-data-overview-20261207-de.png" alt="Seite Stammdaten mit den Gruppen BOD Eingangsdaten, ERP-API-Daten, Importiert und DocBits Stammdaten links und der Tabelle Lieferant mit Suche, Aktionen und Seitennavigation rechts"><figcaption><p>Die Seite <strong>Stammdaten</strong>: links die vier Datengruppen (<strong>BOD Eingangsdaten</strong> ist aufgeklappt), rechts die Tabelle <strong>Lieferant</strong> mit Suche, <strong>Aktionen</strong> und Seitennavigation. Die Tabellenwerte sind in diesem Beispiel nicht gefüllt.</p></figcaption></figure>

Verwandte Seiten im selben Menü: [Wertelisten](list-of-values.md) und [Regelverwaltung](rule-manager/README.md).

## Datenquellen

Das linke Panel gruppiert Ihre Stammdaten in vier Kategorien. Jede Gruppe enthält je Stammdatentyp eine Tabelle.

| Quelle | Inhalt | Was Sie tun können |
|--------|--------|--------------------|
| **BOD Eingangsdaten** | Daten, die Sie aus Ihrem ERP als BOD-Nachrichten erhalten: Lieferant, Lieferantenkonten, Bestellung, Purchase Order Header, Purchase_order_address, Wareneingang und Wareneingang Lines. | Durchsuchen und suchen. Der Inhalt wird durch den BOD-Import gefüllt, siehe [Stammdaten importieren](../../../infor-integration-and-configuration/importing-customer-master-data/README.md). |
| **ERP-API-Daten** | Daten aus Ihren eigenen API-Endpunkten ([Benutzerdefinierte Stammdaten](../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)). | Das Zahnradsymbol erscheint nur, wenn das Modul **Custom Master Data** aktiv ist (**Einstellungen → Dokumentenverarbeitung → Modul → Document Integration**). Es öffnet den Dialog **Benutzerdefinierte Stammdaten** mit **Vorlage erstellen** und **Endpunkt erstellen**. |
| **Importiert** | Tabellen, die Sie selbst als CSV-Dateien hochladen. | Klicken Sie auf **+**, um den Dialog **CSV hochladen** zu öffnen (siehe unten). |
| **DocBits Stammdaten** | In DocBits selbst gepflegte Stammdaten, zum Beispiel Supplier_item_number_mapping_2 und Customer_item_alias. | Durchsuchen und suchen. |

## Datentabelle

Wenn Sie eine Tabelle auswählen, öffnet sie sich rechts. Tabs lassen sich schließen und per Drag-and-drop neu anordnen.

* **Suche nach Spalten** und **Suche Zeichenfolge** – wählen Sie eine Spalte (die Liste enthält jede Spalte der Tabelle) und geben Sie den gesuchten Text ein. So finden Sie auch die genauen Spaltennamen einer Tabelle.
* **Spaltenköpfe** – sortieren Sie mit den Pfeilen; das Spaltenmenü bietet weitere Optionen.
* **Seitennavigation** – Schaltflächen für erste, vorherige, nächste und letzte Seite.
* **Aktionen** – Menü mit vier Einträgen:
  * **Als CSV herunterladen** – exportiert die Tabelle.
  * **Alias aktualisieren** – wählen Sie eine Tabelle (**Select Table**) und geben Sie einen **Alias** ein, einen Anzeigenamen, an dem Benutzer die Tabelle erkennen.
  * **Leere Spalten ausblenden** – blendet Spalten ohne Werte aus, sodass breite Tabellen übersichtlicher werden.
  * **Benutzerdefinierte Spaltenbezeichnung aktualisieren** – gibt den generischen Spalten (zum Beispiel Custom Field 1 / `custom_field_1`) eine aussagekräftige Überschrift. Das ändert nur die angezeigte Bezeichnung, nicht die Daten.

<figure><img src="../../../.gitbook/assets/master-data-actions-menu-20261207-de.png" alt="Menü Aktionen einer Stammdatentabelle mit Als CSV herunterladen, Alias aktualisieren, Leere Spalten ausblenden und Benutzerdefinierte Spaltenbezeichnung aktualisieren"><figcaption><p>Das Menü <strong>Aktionen</strong> einer Tabelle.</p></figcaption></figure>

## CSV-Datei hochladen

Mit **+** neben **Importiert** laden Sie eine eigene Tabelle hoch.

<figure><img src="../../../.gitbook/assets/master-data-upload-csv-20261207-de.png" alt="Dialog CSV hochladen mit Datenart, Datei, Begrenzungszeichen, Zum Konflikt, Alle ersetzen und ID automatisch generieren"><figcaption><p>Der Dialog <strong>CSV hochladen</strong> mit seinen Standardwerten: Begrenzungszeichen <code>;</code> und <strong>Zum Konflikt</strong> REPLACE.</p></figcaption></figure>

| Feld | Bedeutung | Standard |
|------|-----------|----------|
| **Datenart** | Die Tabelle, in die die Daten geladen werden. | – |
| **Datei** | Die hochzuladende CSV-Datei. | – |
| **Begrenzungszeichen** | Zeichen, das die Spalten in der Datei trennt (`;` oder `,`). Wählen Sie das Zeichen, das Ihre Datei verwendet, sonst werden die Spalten nicht korrekt getrennt. | `;` |
| **Zum Konflikt** | Was passiert, wenn bereits eine Zeile mit derselben ID existiert. **REPLACE** überschreibt die vorhandene Zeile; **IGNORE** behält die vorhandene Zeile und fügt nur neue hinzu. | REPLACE |
| **Alle ersetzen** | Löscht vor dem Upload die vorhandenen Daten der Tabelle, sodass die Tabelle danach genau den Dateiinhalt enthält. Verwenden Sie dies nur für vollständige Aktualisierungen; die alten Daten lassen sich nicht wiederherstellen. | Aus |
| **ID automatisch generieren** | Lässt DocBits die Zeilen-IDs erzeugen, statt sie aus der Datei zu lesen. | Aus |

## Einstellungen

Klicken Sie unten links im Datenquellen-Panel auf **Einstellungen** (Zahnradsymbol). Es gibt keine Schaltfläche zum Speichern: Jede Änderung wird sofort gespeichert.

<figure><img src="../../../.gitbook/assets/master-data-settings-20261207-de.png" alt="Reiter Einstellungen mit dem Schalter Lieferanten-BOD und dem Assistenten zum Löschen von Bestellungen mit geöffneter Liste Bestellung löschen nach"><figcaption><p>Der Reiter <strong>Einstellungen</strong> mit geöffneter Liste <strong>Bestellung löschen nach</strong>. Es wurde nichts ausgewählt.</p></figcaption></figure>

### Lieferanten-BOD

**Synchronisierung mehrerer Lieferantenkonten zulassen** – steuert, was passiert, wenn ein Lieferanten-BOD mehrere `<FinancialParty>`-Elemente enthält (typischerweise, weil der Lieferant mehrere IBANs oder Bankkonten hat).

* **Aktiviert**: Alle `<FinancialParty>`-Einträge werden gespeichert, sodass für den Lieferanten mehrere finanzielle Attribute abgelegt werden können.
* **Deaktiviert** (Standard): Nur das zuletzt gefundene `<FinancialParty>`-Element wird gespeichert; frühere (zum Beispiel zusätzliche IBANs) werden ignoriert.

Die Einstellung gilt für BODs, die nach der Änderung importiert werden. Aktivieren Sie sie nur, wenn Sie gegen mehrere Bankkonten je Lieferant validieren.

### Assistent zum Löschen von Bestellungen

**Bestellung löschen nach** – hält Ihre Bestelldaten klein, indem alte, abgeschlossene Bestellungen automatisch entfernt werden.

* **Optionen**: 90T, 180T, 1 Jahr, 2, 3, 4 oder 5 Jahre.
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
