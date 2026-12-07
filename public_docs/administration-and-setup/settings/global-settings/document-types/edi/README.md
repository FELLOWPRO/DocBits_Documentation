# Elektronische Dokumente und EDI-Konfiguration

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits-Anleitung für E-Rechnungen: XRechnung und ZUGFeRD (Factur-X) verarbeiten, Daten validieren und Workflows automatisieren
{% endembed %}

Elektronische Dokumente wie XRechnung, ZUGFeRD/Factur-X, CFDI oder FatturaPA kommen als XML oder als hybrides PDF. DocBits liest die Datei, extrahiert die Rechnungsdaten und erzeugt daraus ein lesbares PDF. In den **E-Doc**-Einstellungen liegen die Regeln für jedes Format, das Ihre Organisation verwendet.

**Wann brauchen Sie diese Seite?** In den meisten Fällen genügen die Standardregeln, und Sie müssen nichts ändern. Öffnen Sie die E-Doc-Verwaltung, wenn ein Feld von der falschen Stelle gelesen wird, ein Dokumenttyp wie die Gutschrift nicht erkannt wird oder Ihr Kunde eine Layoutänderung im lesbaren PDF wünscht. Das Ändern von Regeln ist eine Aufgabe für Administratoren, die das jeweilige XML-Format kennen. Die E-Doc-Seiten zeigen **Neu**, **Alle auf Standard zurücksetzen** und **Löschen** nur Administratoren; die übrigen Aktionen sind für jeden Benutzer sichtbar, der die Seite öffnen kann. Beschränken Sie den Zugriff auf die Seite daher auf Personen, die Regeln ändern sollen.

{% hint style="warning" %}
**Auswirkung auf laufende Dokumente:** Die aktive Version einer Regel gilt für alle neuen elektronischen Dokumente dieses Formats in Ihrer Organisation. Testen Sie Änderungen zuerst an einem Entwurf mit einem Beispieldokument und aktivieren Sie den Entwurf erst, wenn das Ergebnis stimmt. Bereits verarbeitete Dokumente werden durch das Aktivieren einer neuen Version nicht verändert.
{% endhint %}

## Die E-Doc-Verwaltung öffnen

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Wählen Sie den Dokumenttyp, zum Beispiel **Rechnung**, und öffnen Sie **E-Doc** in der Fußzeile der Karte. Der Link erscheint nur bei Dokumenttypen, die elektronische Dokumente unterstützen.

Die Formate sind nach Ländern gruppiert. Jedes Land zeigt seine Flagge, seinen Namen und wie viele Formate es enthält.

<figure><img src="../../../../../.gitbook/assets/edoc-format-list-de.png" alt="Die E-Doc-Verwaltung mit nach Ländern gruppierten Formaten, jedes Land mit Flagge, Name und Anzahl der Formate"><figcaption><p>Die Formate sind nach Ländern gruppiert und anfangs eingeklappt.</p></figcaption></figure>

Wählen Sie ein Land, um seine Formate zu öffnen. Innerhalb eines Landes steht die neueste Version zuerst. Kombinierte Formate wie Factur-X / ZUGFeRD liegen unter Deutschland. Das Suchfeld durchsucht Format- und Ländernamen gleichzeitig; DocBits merkt sich Ihre Suche pro Benutzer und Dokumenttyp.

<figure><img src="../../../../../.gitbook/assets/edoc-country-germany-de.png" alt="Deutschland in der E-Doc-Verwaltung geöffnet, mit den deutschen Formaten und ihrer Anzahl an Schritten"><figcaption><p>Öffnen Sie ein Land, um seine Formate zu sehen.</p></figcaption></figure>

## Formate und ihre Schritte

Jedes Format zeigt seine Schritte als drei Karten mit Pfeilen, in der Reihenfolge, in der DocBits sie ausführt:

| Schritt | Was er tut |
| --- | --- |
| **Transformation** | Bildet das eingehende XML auf das DocBits-XML ab. |
| **Extraktionspfade** | Legt fest, welche Werte DocBits aus dem transformierten XML übernimmt. |
| **Vorschau** | Legt das Layout des lesbaren PDFs fest, das DocBits erzeugt. |

Weitere Attribute des Formats, zum Beispiel der Structure Descriptor bei EDI-Formaten, stehen unter den Karten. Jede Karte zeigt, ob der Schritt **Standard** oder **Benutzerdefiniert** ist, seinen Typ (XSLT oder JSON), seine Versionsnummer und sein Datum. Ein Land und ein Format zeigen ein Badge **benutzerdefiniert** mit der Anzahl der enthaltenen benutzerdefinierten Schritte.

<figure><img src="../../../../../.gitbook/assets/edoc-format-pipeline-de.png" alt="Ein in der E-Doc-Verwaltung aufgeklapptes Format mit den Karten Transformation, Extraktionspfade und Vorschau, verbunden durch Pfeile"><figcaption><p>Die drei Schritte eines Formats: Transformation, Extraktionspfade und Vorschau.</p></figcaption></figure>

Wählen Sie eine Karte, um diesen Schritt zu öffnen. Das Drei-Punkte-Menü einer Karte bietet diese Aktionen:

| Aktion | Wann | Was sie bewirkt |
| --- | --- | --- |
| **Anpassen** | Standardschritt | Erstellt die eigene Kopie Ihrer Organisation (Version 1 Ihres benutzerdefinierten Schritts) und öffnet sie. Der Standard bleibt unverändert. |
| **Bearbeiten** | Benutzerdefinierter Schritt | Öffnet den Schritt. |
| **Auf Standard zurücksetzen** | Benutzerdefinierter Schritt | Entfernt Ihren benutzerdefinierten Schritt mit **allen seinen Versionen**, sodass wieder der Standard gilt. Dies kann nicht rückgängig gemacht werden. |
| **Löschen** | Administratoransicht | Löscht den benutzerdefinierten Schritt mit allen seinen Versionen. Ein Standardschritt kann nicht gelöscht werden. Dies kann nicht rückgängig gemacht werden. |

<figure><img src="../../../../../.gitbook/assets/edoc-card-menu-20261207-de.png" alt="Drei-Punkte-Menü der Karte Transformation des EDI-Formats mit der Aktion Anpassen"><figcaption><p>Das Drei-Punkte-Menü eines Standardschritts bietet <strong>Anpassen</strong>.</p></figcaption></figure>

Über den Karten fügt **Neu** ein zusätzliches Attribut für das Format hinzu, und **Alle auf Standard zurücksetzen** (nur sichtbar, wenn benutzerdefinierte Schritte existieren) entfernt alle benutzerdefinierten Schritte des Formats mit allen ihren Versionen. Die Oberfläche zeigt **Neu**, **Alle auf Standard zurücksetzen** und **Löschen** nur Administratoren.

## Einen Schritt bearbeiten

Die Detailseite hat für alle drei Schritte den gleichen Aufbau:

* Die Kopfzeile zeigt das Format und ein Dropdown mit seinen Versionen, inklusive des Status jeder Version. Aus dem Dropdown heraus können Sie eine Version aktivieren, bearbeiten oder löschen.
* **Builder**, **Code** und **Ablauf** wechseln zwischen dem visuellen Editor, dem zugrunde liegenden Stylesheet bzw. JSON und dem Pipeline-Ergebnis.
* **Beispieldokument** bietet die neuesten Dokumente dieses Formats an; Sie können auch eine Dokument-ID oder URL einfügen.
* **Alle Schritte ausführen** führt Transformation, Extraktion und Vorschau für das Beispieldokument in einem Durchlauf aus. Ein Durchlauf ist auf 5 MB pro Wert und 20 Durchläufe pro Minute für Ihre Organisation begrenzt; warten Sie einen Moment, wenn DocBits zu viele Anfragen meldet.
* **Speichern** (oder **Strg + S**) speichert einen Entwurf. Speichern ist deaktiviert, solange das XML (XSLT) oder JSON ungültig ist, sodass Fehler abgefangen werden, bevor sie gespeichert werden.
* Wenn Sie einen Schritt mit nicht gespeicherten Änderungen verlassen, fragt DocBits, ob Sie abbrechen, verwerfen oder speichern möchten.

<figure><img src="../../../../../.gitbook/assets/edoc-version-dropdown-20261207-de.png" alt="Das geöffnete Versions-Dropdown der EDI-Transformation in der Kopfzeile mit v4 Aktiv, v3 Genehmigt und v2 Genehmigt samt Datum, Häkchen zum Aktivieren und Stiften zum Bearbeiten"><figcaption><p>Das Versions-Dropdown listet jede Version mit ihrem Status und bietet die Aktionen Aktivieren und Bearbeiten.</p></figcaption></figure>

Das Bearbeiten einer aktiven oder bereits verwendeten Version ändert diese nicht: DocBits erstellt eine Entwurfskopie und öffnet diese. Ein Standardschritt wird nie geändert: Die erste Bearbeitung erstellt die eigene Kopie Ihrer Organisation. Ein unbenutzter Entwurf wird direkt bearbeitet. Ein von Hand geschriebener Schritt ist noch keine Builder-Vorlage: Der Tab **Builder** weist darauf hin und bietet **Neue Version erstellen und umwandeln** an, und der Tab **Code** zeigt dasselbe Angebot als Banner (**In Builder-Vorlage umwandeln**). Die Umwandlung erstellt eine neue Version, und das Original bleibt erhalten.

<figure><img src="../../../../../.gitbook/assets/edoc-convert-to-builder-20261207-de.png" alt="Tab Builder des Schritts Vorschau des EDI-Formats mit dem Hinweis Dieser Schritt ist noch keine Builder-Vorlage und den Schaltflächen Code anzeigen und Neue Version erstellen und umwandeln"><figcaption><p>Ein von Hand geschriebener Schritt bietet an, in eine Builder-Vorlage umgewandelt zu werden.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-detail-de.png" alt="Die Detailseite einer Transformation mit Versions-Dropdown, den Tabs Builder, Code und Ablauf, der Beispieldokument-Auswahl und dem Stylesheet im Code-Editor"><figcaption><p>Die Detailseite: Versions-Dropdown in der Kopfzeile, Tabs Builder, Code und Ablauf, Beispieldokument und der Schritt selbst.</p></figcaption></figure>

### Transformation

Der **Builder** zeigt das Quell-XML links, das Mapping in der Mitte und das resultierende XML rechts. Wählen Sie ein Element im Quellbaum und ziehen Sie es auf ein Feld, oder fügen Sie einen festen Textwert hinzu.

Ein Feld kann aus mehreren Teilen bestehen, und jeder Teil kann eine Bedingung haben: **existiert**, **fehlt**, **ist gleich**, **ist nicht gleich** oder ein freier XPath-Ausdruck, verknüpft mit **alle** oder **eine**. Die drei Bereiche lassen sich in der Größe ändern, und der Ergebnisbereich hat eine **Felder**-Liste und die **XML**-Ansicht.

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-builder-20261207-de.png" alt="Tab Builder der EDI-Transformation mit dem Quell-XML-Baum links, dem Mapping mit Bedingungen in der Mitte und dem Ergebnis mit den Ansichten Felder und XML rechts; noch kein Beispieldokument gewählt"><figcaption><p>Der Transformations-Builder: Quell-XML, Mapping mit Bedingungen und Ergebnis.</p></figcaption></figure>

### Extraktionspfade

Der Extraktionspfade-Builder zeigt das DocBits-XML links, die Felder in der Mitte und den Pfad, den jedes Feld verwendet, rechts. Wählen Sie ein Feld und legen Sie seinen Pfad fest; bestehende Einträge, auch ältere flache Einträge, funktionieren weiter.

<figure><img src="../../../../../.gitbook/assets/edoc-extraction-paths-builder-de.png" alt="Der Extraktionspfade-Builder mit dem DocBits-XML-Baum links, der Feldliste in der Mitte und dem XPath jedes Felds rechts"><figcaption><p>Der Extraktionspfade-Builder: DocBits-XML, Felder und ihre Pfade.</p></figcaption></figure>

### Vorschau

Der Vorschau-Builder ordnet das PDF mit Drag-and-drop-Blöcken an und zeigt das Ergebnis daneben. Seitengröße, Ränder, Schriftgröße, Farben und Blockabstände werden für das ganze Dokument festgelegt und gelten für jeden Block.

### Ablauf

**Ablauf** zeigt die gesamte Pipeline für das gewählte Beispieldokument: was die Transformation erzeugt hat, welche Werte die Extraktionspfade gefunden haben und wie die Vorschau sie darstellt. So prüfen Sie eine Änderung von Anfang bis Ende, ohne die Seite zu verlassen.

<figure><img src="../../../../../.gitbook/assets/edoc-flow-tab-20261207-de.png" alt="Tab Ablauf der EDI-Transformation mit der Pipeline Quell-XML, Transformation, DocBits-XML, Extraktionspfade mit Felder und Tabellen sowie Vorschau mit Vorschaudokument; der Detailbereich verlangt zuerst ein Beispieldokument"><figcaption><p>Der Tab Ablauf zeigt die gesamte Pipeline. Wählen Sie ein Beispieldokument, um die Daten in jeder Stufe zu sehen.</p></figcaption></figure>

## Wirksame Regeln und Aktivierung

Ihre Organisation kann eine eigene Version einer Regel haben, die dann für dieses Format Vorrang vor dem Standard hat. Eine neue oder geänderte Version ist ein **Entwurf**, bis Sie sie über das Versions-Dropdown in der Kopfzeile aktivieren; nur die aktive Version läuft. Um zu einer früheren benutzerdefinierten Version zurückzukehren, aktivieren Sie sie erneut. Um zur Standardregel zurückzukehren, verwenden Sie **Auf Standard zurücksetzen**; dabei werden auch Ihre benutzerdefinierten Versionen entfernt.

Wird eine elektronische Gutschrift als Rechnung angezeigt, folgen Sie der [Anleitung zur Fehlerbehebung bei der Klassifizierung](credit-note-recognized-as-invoice.md). Sie behandelt die Standard- oder organisationsspezifische Quelle, Typcodes, Extraktionspfade und sicheres Aktivieren.

## Länderanleitungen

Die Länderanleitungen listen für jedes Land die genauen Formatbezeichnungen, die XML-Syntax, die Versionen und die verfügbaren Regelkomponenten auf: [eDocs-Formate, Versionen und Länderanleitungen](supported-electronic-documents/README.md). Beispieldateien und Export-Screenshots finden Sie unter [E-Rechnungs-Beispiele](e-invoice-examples/README.md).

## Verwandte Seiten

* [EDI-Einstellungen](edi/README.md)
* [Leitfaden zur EDI-Transformationsdatei](edi/edi-transformation-file-guide.md)
* [Unterstützte elektronische Dokumente](supported-electronic-documents/README.md)

Die Screenshots auf dieser Seite zeigen die deutsche Benutzeroberfläche.
