# EDI-Zuordnungen

Die Seiten zu den EDI-Zuordnungen sind Referenztabellen. Jede Zeile nennt ein DocBits-Feld, das EDI-Element (Segment und Position, zum Beispiel `BIG02`), das seinen Wert üblicherweise liefert, und eine kurze Beschreibung. Zeilen, die mit „noch nicht zugeordnet“ markiert sind, haben in der Referenz kein Quellelement. Verwenden Sie die Tabellen, wenn Sie die Transformation und die Extraktionspfade für einen EDI-Dokumenttyp vorbereiten oder prüfen; wie EDI konfiguriert wird, steht unter [EDI-Einstellungen](../README.md).

So finden Sie die Zuordnungshierarchie in der aktuellen Anwendung:

1. Öffnen Sie **Einstellungen → Dokumenttypen** und suchen Sie den Dokumenttyp, den Sie für das elektronische Dokument verwenden, zum Beispiel **Rechnung**.
2. Auf der Karte **Rechnung** finden Sie unten **E-Doc**. Öffnen Sie diesen Link, um die Zuordnungen nach Format anzuzeigen.
3. Suchen Sie **EDI** in der Formatliste und klappen Sie die Gruppe auf. Die abgebildete Hierarchie enthält **STRUCTURE DESCRIPTOR**, **TRANSFORMATION**, **PREVIEW** und **EXTRACTION PATHS**. Die Spalten zeigen Name, Status, Typ, Version und Datum der letzten Änderung jedes Teils.

<figure><img src="../../../../../../../.gitbook/assets/doc-type-invoice-0101-de.png" alt="Karte „Rechnung“ mit dem Link „E-Doc“ in der unteren Leiste" width="800"><figcaption><p>Öffnen Sie für EDI-Zuordnungen den Link „E-Doc“ auf der Karte des passenden Dokumenttyps.</p></figcaption></figure>

<figure><img src="../../../../../../../.gitbook/assets/doc-type-edi-0101-de.png" alt="EDI-Gruppe mit vier Einträgen für Strukturbeschreibung, Transformation, Vorschau und Extraktionspfade" width="800"><figcaption><p>Die Spalte „Status“ zeigt, ob Ihre Organisation die Standarddatei oder eine angepasste Version verwendet.</p></figcaption></figure>

Öffnen Sie die Seite für den Nachrichtentyp, mit dem Sie arbeiten:

* [EDI 810 (Rechnung) – Zuordnung](edi-810-invoice-mapping.md)
* [EDI 850 (Bestellung) – Zuordnung](edi-850-purchase-order-mapping.md)
* [EDI 855 (Bestellbestätigung) – Zuordnung](edi-855-purchase-order-acknowledgement-mapping.md)
* [EDI 856 (Versandanzeige) – Zuordnung](edi-856-advance-shipment-notice-mapping.md)

Die Tabellen sind beispielhaft. Prüfen Sie jede Zuordnung anhand der Implementierungsanleitung Ihres Partners und testen Sie mit einer repräsentativen Datei, bevor Sie sich darauf verlassen.
