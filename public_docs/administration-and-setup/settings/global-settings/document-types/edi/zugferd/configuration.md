# ZUGFeRD-Konfiguration

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits-Anleitung für E-Rechnungen: XRechnung und ZUGFeRD (Factur-X) verarbeiten, Daten validieren und Workflows automatisieren
{% endembed %}

ZUGFeRD-Rechnungen funktionieren sofort: Die Standardkonfiguration ist immer aktiv. Ändern Sie sie nur, wenn die Dateien Ihrer Lieferanten Werte an Stellen enthalten, die der Standard nicht liest, oder wenn Sie ein zusätzliches Feld in der Validierungsmaske benötigen. Diese Seite erklärt, wo Sie die drei Konfigurationsschritte eines ZUGFeRD-Formats ändern und wie Sie eine Änderung sicher in Betrieb nehmen. Die Liste der Felder, die DocBits standardmäßig liest, steht in der [ZUGFeRD-Übersicht](README.md).

## Unterstützte Versionen

DocBits unterstützt die ZUGFeRD-Versionen 1.0, 2.0, 2.1, 2.2, 2.3, 2.3.2, 2.4 und 2.5 (CII und UBL), jeweils mit eigenen E-Doc-Einträgen. Einzelheiten stehen in der [Versionstabelle](README.md#unterstutzte-zugferd-versionen) und in der [Anleitung Deutschland](../supported-electronic-documents/germany.md).

## Die Konfiguration öffnen

1. Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Rechnung**.
2. Klicken Sie auf **E-Doc**. Die Liste zeigt alle verfügbaren elektronischen Dokumentformate, nach Ländern gruppiert.
3. Öffnen Sie die ZUGFeRD-Version, die Sie ändern möchten. Jede Version hat die drei Schritte **Transformation**, **Preview** und **Extraction Paths**.

## Welchen Schritt ändere ich?

| Schritt | Was er tut | Ändern Sie ihn, wenn |
| --- | --- | --- |
| **Transformation** | Liest das XML im PDF und speichert die Werte in einer neuen, einfacheren XML-Struktur. | Ein Wert an einer Stelle steht, die der Standard nicht liest, oder Sie einen Wert ableiten möchten. |
| **Preview** | Erzeugt eine lesbare Ansicht des Dokuments. | Nur bei **Factur-X**. ZUGFeRD-Dokumente verwenden das Original-PDF als Vorschau. |
| **Extraction Paths** | Füllt die DocBits-Felder in der Validierungsmaske, zum Beispiel die Rechnungstabelle. | Sie einen anderen XML-Wert in einem vorhandenen DocBits-Feld wünschen oder ein neues Feld gefüllt werden soll. |

## Einen Schritt sicher ändern

Alle drei Schritte folgen demselben Muster. Ein Entwurf wirkt sich erst auf produktive Dokumente aus, wenn Sie ihn aktivieren.

1. Öffnen Sie den Schritt (**Transformation**, **Preview** oder **Extraction Paths**).
2. Legen Sie mit dem **Stiftsymbol** einen neuen Entwurf an und wählen Sie ihn aus.
3. Legen Sie ein neues Feld an oder ändern Sie ein bestehendes (siehe die schrittspezifischen Hinweise unten).
4. Klicken Sie auf **Save**. Das Speichern sichert nur einen Entwurf.
5. Testen Sie den Entwurf mit dem Testbereich der **Preview** und einem repräsentativen hochgeladenen Dokument.
6. Aktivieren Sie den Entwurf mit dem **Häkchen**.

{% hint style="warning" %}
Nach der Aktivierung wird die neue Version für alle künftigen ZUGFeRD-Dokumente dieses Formats in Ihrer Organisation verwendet. Testen Sie zuvor mit einer repräsentativen Rechnung und einer Gutschrift.
{% endhint %}

### Transformation

In der Transformation legen Sie den Pfad fest, der einen Wert in der XML-Datei findet, und speichern ihn in einer neuen Struktur, wodurch sich später leichter auf die Daten zugreifen lässt.

Wenn Sie hier Werte hinzufügen oder umbenennen, müssen Sie in der **Preview** und in den **Extraction Paths** die **neu erstellten XML-Pfade** verwenden, nicht die ursprünglichen.

### Preview

Die Preview wird nur für **Factur-X** verwendet, nicht für ZUGFeRD; ZUGFeRD verwendet das Original-PDF. Für Factur-X erzeugt sie eine für Benutzer lesbare Version des Dokuments, die Sie mit HTML anpassen können. Wenn Sie die Transformation geändert haben, verweisen Sie im Preview-Layout auf die neuen XML-Pfade.

### Extraction Paths

Die Extraction Paths füllen die Validierungsmaske, etwa die Rechnungstabelle oder die im Rechnungslayout konfigurierten Felder.

* Die linke Seite ist die **DocBits-Feld-ID**. Die IDs finden Sie unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Rechnung → Felder**.
* Die rechte Seite ist der **Pfad zum Wert**, der in der Transformation erstellt wurde.

## Verwendete Regeln und Aktivierung

Organisationsspezifische Regeln haben Vorrang vor den Standardregeln für das erkannte eDoc-Format. Prüfen Sie die aktive Transformation und prüfen Sie, welcher Knoten im transformierten XML `invoice_type` liefert; der Pfad hängt vom Format ab. Eine gerenderte Preview belegt nicht den gespeicherten Dokumenttyp. Die [Anleitung zur Fehlerbehebung bei der Klassifizierung](../credit-note-recognized-as-invoice.md) erläutert die Codes 381/261, spätere Skripte und Vorsichtsmaßnahmen bei der erneuten Verarbeitung.
