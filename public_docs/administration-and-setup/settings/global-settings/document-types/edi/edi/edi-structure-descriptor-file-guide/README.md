# Leitfaden zur EDI-Structure-Descriptor-Datei

## 1. Überblick

Die **Structure-Descriptor-Datei** ist eine **JSON**-Datei, die festlegt, wie sich wiederholende EDI-Segmente (zum Beispiel `N1`–`N4`) zu einer strukturierten Ausgabe zusammengefasst werden. Sie ist der erste Schritt der EDI-Verarbeitung:

* **Präzises Parsen** zusammengehöriger Segmente als einzelne Einheiten.
* **Konsistente Ausgabe** für die [Transformation](../edi-transformation-file-guide.md) und nachgelagerte Systeme.

_Ein vollständiges Beispiel mit Details zu den Segmenten finden Sie unter_ [_Structure-Descriptor-Beispiel_](edi-structure-descriptor.md)_._

## 2. Zugriff und grundlegende Bearbeitung

#### **Zugriff auf die Datei**

1. Öffnen Sie in den **Einstellungen** die **Dokumenttypen**. Wählen Sie bei **Bestellung** die Option **E-Doc**.

    <figure><img src="../../../../../../../.gitbook/assets/edi-structure-list-20270101-de.png" alt="EDI-Konfiguration einer Bestellung mit der JSON-Karte unter den drei Verarbeitungsschritten"><figcaption><p>Die Strukturbeschreibung steht links unten unter der Transformation.</p></figcaption></figure>

2. Klappen Sie **International & sonstige** und danach **EDI** auf.
3. Öffnen Sie unter den drei Verarbeitungsschritten die JSON-Karte **Strukturbeschreibung**. Im Editor ist das der vierte Reiter.

#### **Umgang mit Entwürfen**

Öffnen Sie oben die Versionsliste, im Beispiel über **v1**. DocBits verwendet die mit **Aktiv** markierte Version.

* Wählen Sie **Bearbeiten**, um einen Entwurf anzulegen. Die aktive Version bleibt unverändert.
* **Entwürfe löschen**: Über das Papierkorbsymbol 🗑️ entfernen Sie nicht benötigte, inaktive Entwürfe.
* **Änderungen aktivieren**: Klicken Sie auf das Häkchen-Symbol ✅ eines Entwurfs, um Ihre Änderungen zu bestätigen und zu veröffentlichen.
* **Speichern** ist deaktiviert, solange das JSON ungültig ist.
  * <mark style="color:red;">**Hinweis**</mark>: Beim Aktivieren einer neuen Version wird die vorherige **automatisch deaktiviert**.

<figure><img src="../../../../../../../.gitbook/assets/edi-structure-detail-20270101-de.png" alt="JSON-Editor mit der aktiven Version v1 und den Feldern der Gruppe N1"><figcaption><p>Im Beispiel gehören N1, N2, N3, N4 und PER zur selben Gruppe.</p></figcaption></figure>

## 3. Mit einem Beispieldokument testen (geparste Ausgabe)

Prüfen Sie vor der Aktivierung, wie DocBits die Segmente einer Bestellung zusammenfasst.

#### Verwendung

1. Wählen Sie unter **Beispieldokument** die Beispielbestellung `edi_purchase_order.edi`. Für einen Test mit eigenen Daten laden Sie zuerst eine passende EDI-Datei hoch und wählen sie hier aus.
2. Klicken Sie auf **Alle Schritte ausführen** und warten Sie, bis die Verarbeitung abgeschlossen ist.
3. Wechseln Sie zu **Ablauf** und klicken Sie ganz links auf **Quell-XML**.

<figure><img src="../../../../../../../.gitbook/assets/edi-structure-preview-20270101-de.png" alt="Ablauf mit ausgewähltem Quell-XML und dem Beginn der geparsten EDI-Datei unter dem Diagramm"><figcaption><p>Das Quell-XML zeigt die Gruppierung vor der Transformation. Das DocBits-XML zeigt das Ergebnis danach.</p></figcaption></figure>

Suchen Sie im Quell-XML nach `N1`. Prüfen Sie bei mehreren Adressen, ob die Segmente `N2`, `N3` und `N4` jeweils zur richtigen Adresse gehören.

## 4. Videoanleitung

Eine Videoanleitung zu diesem Dateityp finden Sie auf der [Seite „Videos“](../edi-videos.md).\
Nutzen Sie sie, um Einrichtung, Bearbeitung und Vorschau Schritt für Schritt mitzuverfolgen.

**Risiko:** Das Aktivieren eines Entwurfs ersetzt die aktive Version für neue EDI-Dokumente sofort. Prüfen Sie Änderungen in einem Entwurf mit **Alle Schritte ausführen**, bevor Sie sie aktivieren.
