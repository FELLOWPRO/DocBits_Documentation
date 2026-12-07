---
hidden: true
---

# EDI-Attribute konfigurieren

Eine EDI-Vorlage in DocBits besteht aus bis zu vier Dateien für ein E-Doc-Format eines Dokumenttyps. Sie verwalten sie alle unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc**: Öffnen Sie die Formatgruppe (zum Beispiel **EDI**); jede Datei wird als Karte mit den Chips **Standard** oder **Benutzerdefiniert**, ihrem Typ (JSON oder XSLT), ihrer Version und ihrem Datum angezeigt.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-de.png" alt="Das EDI-Format in der E-Doc-Verwaltung mit den Karten Transformation, Extraktionspfade und Vorschau, verbunden durch Pfeile, und der Strukturbeschreibung darunter, jeweils mit Standard und ihrem Typ"><figcaption><p>Die drei Schritte des EDI-Formats und die Strukturbeschreibung.</p></figcaption></figure>

Klicken Sie auf eine Karte, um ihren Editor zu öffnen. Die Detailseite zeigt in der Kopfzeile ein Dropdown **Version** (die verwendete Version ist als **Aktiv** gekennzeichnet), die Auswahl **Beispieldokument**, **Alle Schritte ausführen**, den Editor und **Speichern**. In der Code-Ansicht können Sie den Code mit **Formatieren** neu einrücken. Das Bearbeiten einer Standarddatei erstellt zuerst die eigene Kopie Ihrer Organisation als Entwurf; aktivieren Sie eine Version über das Versions-Dropdown, um sie in Betrieb zu nehmen.

| Datei | Typ | Zweck | Details |
| :--- | :--- | :--- | :--- |
| Structure Descriptor | JSON | Gruppiert wiederkehrende EDI-Segmente; DocBits erzeugt daraus ein XML-Zwischenformat. | [Anleitung](edi-structure-descriptor-file-guide/README.md) |
| Transformation | XSLT | Ordnet das XML-Zwischenformat dem strukturierten XML zu, das DocBits verwendet. Es ist keine direkte Umwandlung von JSON in XML. | [Anleitung](edi-transformation-file-guide.md) |
| Extraction Paths | JSON | XPath-Ausdrücke, die das resultierende XML DocBits-Feldern und Tabellenspalten zuordnen. | [Anleitung](edi-extraction-paths-file-guide.md) |
| Preview | XSLT | Lesbare Darstellung des Dokuments; wird getrennt konfiguriert. | [Anleitung](edi-preview-file-guide.md) |

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-transformation-code-20261207-de.png" alt="Der Schritt Transformation des EDI-Formats im Tab Code mit dem Versions-Dropdown (v4 Aktiv), der Schaltfläche Bearbeiten, dem Feld Beispieldokument und dem XSLT-Stylesheet"><figcaption><p>Der Editor der Transformation (XSLT) mit dem Versions-Dropdown in der Kopfzeile.</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-extraction-code-20261207-de.png" alt="Der Schritt Extraktionspfade des EDI-Formats im Tab Code mit der JSON-Zuordnung von Feldern und Tabellen"><figcaption><p>Der Editor der Extraktionspfade (JSON) mit Feld- und Tabellenpfaden.</p></figcaption></figure>

## Vor der Aktivierung testen

Öffnen Sie die Vorlage, die Sie prüfen möchten, wählen Sie ein **Beispieldokument** und klicken Sie auf **Alle Schritte ausführen**. Das Ergebnis zeigt die Ausgabe der ausgewählten Version, sodass Sie sie mit einer repräsentativen Nachricht prüfen können. Testen Sie Felder, Zeilen und Beträge anhand echter Beispiele und prüfen Sie einen Entwurf vor der Aktivierung. Das Gesamtbild finden Sie in der [Übersicht der EDI-Einstellungen](README.md).
