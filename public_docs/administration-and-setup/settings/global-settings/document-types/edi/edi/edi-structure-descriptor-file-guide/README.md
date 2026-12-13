# Leitfaden zur EDI-Structure-Descriptor-Datei

## 1. Überblick

Die **Structure-Descriptor-Datei** ist eine **JSON**-Datei, die festlegt, wie sich wiederholende EDI-Segmente (zum Beispiel `N1`–`N4`) zu einer strukturierten Ausgabe zusammengefasst werden. Sie ist der erste Schritt der EDI-Verarbeitung:

* **Präzises Parsen** zusammengehöriger Segmente als einzelne Einheiten.
* **Konsistente Ausgabe** für die [Transformation](../edi-transformation-file-guide.md) und nachgelagerte Systeme.

_Ein vollständiges Beispiel mit Details zu den Segmenten finden Sie unter_ [_Structure-Descriptor-Beispiel_](edi-structure-descriptor.md)_._

## 2. Zugriff und grundlegende Bearbeitung

#### **Zugriff auf die Datei**

1. Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen** und öffnen Sie **E-Doc** für den Dokumenttyp, den Sie konfigurieren möchten (zum Beispiel _Bestellung_). Diese Dateien werden normalerweise von Administratoren gepflegt.

    <figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-list-en.png" alt="Ältere Ansicht der Seite E-Doc mit aufgeklapptem EDI-Format und der Zeile STRUCTURE DESCRIPTOR (JSON) oberhalb von TRANSFORMATION, PREVIEW und EXTRACTION PATHS (englische Oberfläche)"><figcaption><em>Abbildung · Englisch</em> — Öffnen Sie E-Doc für Ihren Dokumenttyp; das EDI-Format listet seine Konfigurationsdateien auf.</figcaption></figure>

2. Klappen Sie das Format **EDI** auf. Seine Schritte werden als Pipeline-Karten angezeigt, und der Structure Descriptor ist zusammen mit den anderen Attributen des Formats aufgelistet.
3. Wählen Sie den **Structure Descriptor** (Typ JSON), um ihn zu öffnen.

#### **Umgang mit Entwürfen**

Das Dropdown **Version** in der Kopfzeile listet die Versionen der Datei auf. Die mit **Aktiv** gekennzeichnete Version wird von DocBits verwendet.

* **Einen Entwurf erstellen**: Klicken Sie auf **Bearbeiten** (oder auf den Stift ✏️ im Dropdown), um die Bearbeitung zu beginnen. Die aktive Datei selbst kann nicht direkt bearbeitet werden.
* **Entwürfe löschen**: Über das Papierkorbsymbol 🗑️ entfernen Sie nicht benötigte, inaktive Entwürfe.
* **Änderungen aktivieren**: Klicken Sie auf das Häkchen-Symbol ✅ eines Entwurfs, um Ihre Änderungen zu bestätigen und zu veröffentlichen.
* **Speichern** ist deaktiviert, solange das JSON ungültig ist.
  * <mark style="color:red;">**Hinweis**</mark>: Beim Aktivieren einer neuen Version wird die vorherige **automatisch deaktiviert**.

<figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-detail-en.png" alt="Ältere Ansicht des JSON-Editors des Structure Descriptors mit der Versionsliste links, in der Version 1 als Aktiv markiert ist, und einem Stiftsymbol zum Erstellen eines Entwurfs (englische Oberfläche)"><figcaption><em>Abbildung · Englisch</em> — Die Structure-Descriptor-Datei mit ihrer Versionsliste; über den Stift erstellen Sie einen bearbeitbaren Entwurf.</figcaption></figure>

## 3. Mit einem Beispieldokument testen (geparste Ausgabe)

Mit der Auswahl **Beispieldokument** und **Alle Schritte ausführen** testen Sie, wie eine hochgeladene EDI-Datei mit dem aktuell angezeigten Structure Descriptor geparst wird, bevor Sie eine Änderung aktivieren.

#### Verwendung

* Laden Sie eine EDI-Datei über den üblichen Upload-Ablauf hoch.
* Öffnen Sie die Datei **Structure Descriptor** wie oben beschrieben.
* Wählen Sie unter **Beispieldokument** die hochgeladene Datei aus der Liste der neuesten Dokumente, oder fügen Sie ihre Dokument-ID oder URL ein.

    <div align="left"><figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-preview-en.png" alt="Ältere Ansicht der Structure-Descriptor-Seite mit geöffnetem Testbereich, der das Eingabefeld Document Id und die Schaltfläche Test zeigt (englische Oberfläche)" width="560"><figcaption><em>Abbildung · Englisch</em> — Der Testbereich in der älteren Ansicht; heute wählen Sie ein Beispieldokument und klicken auf Alle Schritte ausführen.</figcaption></figure></div>

* Klicken Sie auf **Alle Schritte ausführen**.
* Die resultierende **strukturierte Ausgabe** wird neben dem Editor angezeigt.

Das ist besonders hilfreich, um Zuordnungen zu debuggen und strukturelle Gruppierungen in Echtzeit zu prüfen. Dazu ist ein repräsentatives EDI-Dokument Ihres eigenen Formats erforderlich; das angezeigte Ergebnis hängt von der hochgeladenen Datei ab.

## 4. Videoanleitung

Eine Videoanleitung zu diesem Dateityp finden Sie auf der [Seite „Videos“](../edi-videos.md).\
Nutzen Sie sie, um Einrichtung, Bearbeitung und Vorschau Schritt für Schritt mitzuverfolgen.

**Risiko:** Das Aktivieren eines Entwurfs ersetzt die aktive Version für neue EDI-Dokumente sofort. Prüfen Sie Änderungen in einem Entwurf mit **Alle Schritte ausführen**, bevor Sie sie aktivieren.
