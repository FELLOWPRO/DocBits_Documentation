---
description: "XRechnung hat dreizehn Versionen von 1.0 bis 3.0.2, jeweils in CII und UBL (26 Versions- und Syntaxbezeichnungen), plus separate CII-Gutschrifteinträge für die letzten drei Versionen. ZUGFeRD umfasst ältere Profile sowie Einträge für 2.5 in CII und UBL."
---

# Deutschland

Diese Anleitung zeigt, welche E-Rechnungsformate DocBits für Deutschland konfiguriert hat, welche Versionen und Syntaxen die Einträge abdecken und wo Sie sie in den Einstellungen finden. Sie nennt, was Sie prüfen sollten, bevor Sie eine eingehende E-Rechnung aus Deutschland testen.

[Alle Länder und Umfang der Unterstützung](README.md)

## Varianten und Versionsgrenzen

XRechnung hat dreizehn Versionsbezeichnungen von 1.0 bis 3.0.2, jeweils in CII und UBL. ZUGFeRD umfasst ältere Profile sowie Einträge für 2.5 in CII und UBL.

**Syntax:** CII / UBL / PDF + XML

Syntax, Veröffentlichungsversion und Profil sind unterschiedliche Auswahlmerkmale. Leiten Sie aus der gemeinsamen Kennung 1p0 keine Factur-X-Veröffentlichung ab.

## Formate und Komponenten

Jedes Format in der Tabelle hat alle vier Komponenten (Erkennung, Transformation, Preview und Extraction Paths) konfiguriert. Der Dokumenttyp ist der Typ, unter dem die Konfiguration gesucht wird. Eine Transformation kann eine Gutschrift dennoch über eine Rechnungszuordnung klassifizieren. Testen Sie daher eine Gutschrift und prüfen Sie den gespeicherten Dokumenttyp.

### XRechnung

XRechnung ist der deutsche Standard für elektronische Rechnungen an öffentliche Auftraggeber und deren Lieferanten. Er basiert auf EN 16931 und ist in zwei Syntaxen verfügbar, **CII** und **UBL**. DocBits hat für jede der folgenden Versionen in beiden Syntaxen eine Formatbezeichnung (26 Bezeichnungen). Für die Versionen 3.0, 3.0.1 und 3.0.2 hat das CII-Format zusätzlich einen eigenen Gutschrifteintrag, insgesamt also 29 Bezeichnungen.

| Version | Was sie ist | CII | UBL | CII-Gutschrift | Praxishinweis |
| --- | --- | --- | --- | --- | --- |
| 1.0 | Frühe Version | Ja | Ja | - | Für ältere Dokumente beibehalten. |
| 1.1 | Frühe Version | Ja | Ja | - | Für ältere Dokumente beibehalten. |
| 1.2 | Frühe Version | Ja | Ja | - | Für ältere Dokumente beibehalten. |
| 1.2.1 | Frühe Version | Ja | Ja | - | Für ältere Dokumente beibehalten. |
| 1.2.2 | Frühe Version | Ja | Ja | - | Für ältere Dokumente beibehalten. |
| 2.0 | Grundlegende Neustrukturierung mit aktualisierten Validierungsregeln | Ja | Ja | - | Vorherige Generation. |
| 2.0.1 | Fehlerbehebung für 2.0 | Ja | Ja | - | Vorherige Generation. |
| 2.1 | Erweiterte Schematron-Validierungsregeln | Ja | Ja | - | Vorherige Generation. |
| 2.2 | Zusätzliche Geschäftsregeln | Ja | Ja | - | Vorherige Generation. |
| 2.3 | Angleichung an Peppol | Ja | Ja | - | Vorherige Generation. |
| 3.0 | Aktuelle Generation, abgestimmt auf die neuesten Aktualisierungen von EN 16931 | Ja | Ja | Ja | Für neue Dokumente verwenden, sofern Ihr Lieferant keine frühere Version sendet. |
| 3.0.1 | Wartungsversion von 3.0 (Korrekturen, aktualisierte Geschäftsregeln und Schematron-Validierung) | Ja | Ja | Ja | Gleiche Familie wie 3.0. |
| 3.0.2 | Wartungsversion von 3.0 (Korrekturen, aktualisierte Geschäftsregeln und Schematron-Validierung) | Ja | Ja | Ja | Gleiche Familie wie 3.0. |

Die Version, die ein Lieferant verwendet hat, ist im XML angegeben (Customization-Kennung). Verwenden Sie bei der Suche nach der passenden Formatbezeichnung die Version aus der Datei und nicht die, die Sie erwarten. Die Formatbezeichnung, nach der Sie in den Einstellungen suchen, hat die Form `XRECHNUNG <Version> <CII oder UBL>`, zum Beispiel `XRECHNUNG 3.0.2 UBL`.

Feldzuordnung und Konfiguration sind in der [XRechnung-Übersicht](../xrechnung/README.md) und unter [XRechnung-Feldzuordnung](../xrechnung/mapping-xrechnung-in-docbits/README.md) beschrieben.

#### Standard-Vorschauen

<figure><img src="../../../../../../.gitbook/assets/xrechnung-cii-preview.png" alt="Standard-DocBits-Vorschau einer XRechnung-Rechnung in CII-Syntax"><figcaption><p>Standard-DocBits-Vorschau einer XRechnung-CII-Rechnung (das Vorschau-Layout ist für alle Versionen gleich).</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/xrechnung-ubl-preview.png" alt="Standard-DocBits-Vorschau einer XRechnung-Rechnung in UBL-Syntax"><figcaption><p>Standard-DocBits-Vorschau einer XRechnung-UBL-Rechnung (das Vorschau-Layout ist für alle Versionen gleich).</p></figcaption></figure>

### XRechnung-Bestelldokumente

| Format | Dokumenttyp |
| --- | --- |
| `XRECHNUNG ORDER` | Bestellung |
| `XRECHNUNG ORDER RESPONSE` | Auftragsbestätigung |

### ZUGFeRD und weitere

| Format | Dokumenttyp |
| --- | --- |
| `EDNA UTILITY CII` | Rechnung |
| `ZUGFERD 1.0 BASIC` | Rechnung |
| `ZUGFERD 1.0 COMFORT` | Rechnung |
| `ZUGFERD 1.0 EXTENDED` | Rechnung |
| `ZUGFERD 2.2` | Rechnung |
| `ZUGFERD 2.3.2` | Rechnung |
| `ZUGFERD 2.4` | Rechnung |
| `ZUGFERD 2.5 CII` | Rechnung |
| `ZUGFERD 2.5 UBL` | Rechnung |

<details>

<summary>Weitere Konfigurationsbezeichnungen</summary>

Für diese Bezeichnungen gibt es Konfigurationseinträge, aber keine eigenständige Erkennungsregel. Eine generische Familien- oder Identitätsverfeinerung kann einen kompatiblen Pfad auswählen. Ihr Vorhandensein allein belegt nicht, dass diese Veröffentlichung oder dieses Profil automatisch erkannt wird.

- `ZUGFERD 1.0`
- `ZUGFERD 2.1 BASIC`
- `ZUGFERD 2.1 BASIC WL`
- `ZUGFERD 2.1 EN16931`
- `ZUGFERD 2.1 EXTENDED`
- `ZUGFERD 2.1 MINIMUM`
- `ZUGFERD 2.2 BASIC`
- `ZUGFERD 2.2 BASIC WL`
- `ZUGFERD 2.2 EN16931`
- `ZUGFERD 2.2 EXTENDED`
- `ZUGFERD 2.2 MINIMUM`
- `ZUGFERD 2.3`
- `ZUGFERD 2.3 BASIC`
- `ZUGFERD 2.3 BASIC WL`
- `ZUGFERD 2.3 EN16931`
- `ZUGFERD 2.3 EXTENDED`
- `ZUGFERD 2.3 MINIMUM`
- `ZUGFERD 2.3.2 BASIC`
- `ZUGFERD 2.3.2 BASIC WL`
- `ZUGFERD 2.3.2 EN16931`
- `ZUGFERD 2.3.2 EXTENDED`
- `ZUGFERD 2.3.2 MINIMUM`
- `ZUGFERD 2.4 BASIC`
- `ZUGFERD 2.4 BASIC WL`
- `ZUGFERD 2.4 EN16931`
- `ZUGFERD 2.4 EXTENDED`
- `ZUGFERD 2.4 MINIMUM`
- `ZUGFERD 2.5 CII BASIC`
- `ZUGFERD 2.5 CII BASIC WL`
- `ZUGFERD 2.5 CII EN16931`
- `ZUGFERD 2.5 CII EXTENDED`
- `ZUGFERD 2.5 CII MINIMUM`
- `ZUGFERD 2.5 UBL BASIC`
- `ZUGFERD 2.5 UBL BASIC WL`
- `ZUGFERD 2.5 UBL EN16931`
- `ZUGFERD 2.5 UBL EXTENDED`
- `ZUGFERD 2.5 UBL MINIMUM`

</details>

Die Regeln zu Factur-X- und ZUGFeRD-Versionsnummern finden Sie unter [Factur-X / ZUGFeRD: keine Veröffentlichungsversion erfinden](README.md#factur-x--zugferd-keine-veröffentlichungsversion-erfinden).

## Video-Rundgang

Dieses kurze Video führt durch die Formatauswahl und die Konfiguration für Deutschland.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_germany/v2/de.mp4" %}

## Ein Format in Ihrer Organisation prüfen

Bewahren Sie das ursprüngliche XML (oder das PDF mit eingebettetem XML) auf und lesen Sie daraus die angegebene Version oder das Profil. Öffnen Sie anschließend **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Rechnung → E-Doc** und suchen Sie nach der genauen Formatbezeichnung aus der obigen Tabelle. Das allgemeine Vorgehen einschließlich Test und sicherer Aktivierung steht unter [Ein Format in Ihrer Organisation prüfen](README.md#ein-format-in-ihrer-organisation-prüfen). Was die Komponenten bedeuten, erklärt [Die Unterstützungsmatrix richtig lesen](README.md#die-unterstützungsmatrix-richtig-lesen).

## Weiterführende Formatreferenz

<details>

<summary>Detailseiten für jedes Format</summary>

* [🇩🇪 XRECHNUNG, alle Versionen 1.0 bis 3.0.2 (CII und UBL)](germany.md#xrechnung)
* [ZUGFeRD-Übersicht und Konfiguration](../zugferd/README.md)
* [🇩🇪 ZUGFERD 1.0](zugferd-1-0.md)
* [🇩🇪 ZUGFERD 2.2](zugferd-2-2.md)
* [🇩🇪 ZUGFERD 2.3](zugferd-2-3.md)
* [🇩🇪 ZUGFERD 2.3.2](zugferd-2-3-2.md)
* [🇩🇪 ZUGFERD 2.5](zugferd-2-5.md)

</details>
