---
hidden: true
---

# EDI-Attribute konfigurieren

Eine EDI-Vorlage in DocBits besteht aus bis zu vier Dateien für ein E-Doc-Format eines Dokumenttyps. Sie verwalten sie alle unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc**: Öffnen Sie die Formatgruppe (zum Beispiel **EDI**); jede Datei wird als Karte mit den Chips **Standard** oder **Benutzerdefiniert**, ihrem Typ (JSON oder XSLT), ihrer Version und ihrem Datum angezeigt.

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-list-en-20261010.png" alt="Ältere Ansicht der E-Doc-Einstellungsseite mit den vier EDI-Vorlagendateien des Dokumenttyps PURCHASE_ORDER: Structure Descriptor, Transformation, Preview und Extraction Paths (englische Oberfläche)"><figcaption><p>Die EDI-Vorlagendateien eines Dokumenttyps auf der E-Doc-Einstellungsseite.</p></figcaption></figure>

Klicken Sie auf eine Karte, um ihren Editor zu öffnen. Die Detailseite zeigt in der Kopfzeile ein Dropdown **Version** (die verwendete Version ist als **Aktiv** gekennzeichnet), die Auswahl **Beispieldokument**, **Alle Schritte ausführen**, den Editor und **Speichern**. In der Code-Ansicht können Sie den Code mit **Formatieren** neu einrücken. Das Bearbeiten einer Standarddatei erstellt zuerst die eigene Kopie Ihrer Organisation als Entwurf; aktivieren Sie eine Version über das Versions-Dropdown, um sie in Betrieb zu nehmen.

| Datei | Typ | Zweck | Details |
| :--- | :--- | :--- | :--- |
| Structure Descriptor | JSON | Gruppiert wiederkehrende EDI-Segmente; DocBits erzeugt daraus ein XML-Zwischenformat. | [Anleitung](edi-structure-descriptor-file-guide/README.md) |
| Transformation | XSLT | Ordnet das XML-Zwischenformat dem strukturierten XML zu, das DocBits verwendet. Es ist keine direkte Umwandlung von JSON in XML. | [Anleitung](edi-transformation-file-guide.md) |
| Extraction Paths | JSON | XPath-Ausdrücke, die das resultierende XML DocBits-Feldern und Tabellenspalten zuordnen. | [Anleitung](edi-extraction-paths-file-guide.md) |
| Preview | XSLT | Lesbare Darstellung des Dokuments; wird getrennt konfiguriert. | [Anleitung](edi-preview-file-guide.md) |

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-transformation-en-20261010.png" alt="Der Vorlageneditor der Transformation für das EDI-Format des Dokumenttyps PURCHASE_ORDER mit der Versionsliste mit Badge Aktiv, dem XSLT-Code-Editor sowie den Schaltflächen Formatieren und Speichern (englische Oberfläche)"><figcaption><p>Der Editor der Transformation (XSLT) mit der Versionsliste links.</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-extraction-paths-en-20261010.png" alt="Der Vorlageneditor der Extraction Paths für das EDI-Format des Dokumenttyps PURCHASE_ORDER mit der JSON-Datei mit Feld- und Tabellenextraktionspfaden (englische Oberfläche)"><figcaption><p>Der Editor der Extraction Paths (JSON) mit Feld- und Tabellenpfaden.</p></figcaption></figure>

## Vor der Aktivierung testen

Öffnen Sie die Vorlage, die Sie prüfen möchten, wählen Sie ein **Beispieldokument** und klicken Sie auf **Alle Schritte ausführen**. Das Ergebnis zeigt die Ausgabe der ausgewählten Version, sodass Sie sie mit einer repräsentativen Nachricht prüfen können. Testen Sie Felder, Zeilen und Beträge anhand echter Beispiele und prüfen Sie einen Entwurf vor der Aktivierung. Das Gesamtbild finden Sie in der [Übersicht der EDI-Einstellungen](README.md).
