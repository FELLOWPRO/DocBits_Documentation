# EDI-Zuordnungen

Die Seiten zu den EDI-Zuordnungen sind Referenztabellen. Jede Zeile nennt ein DocBits-Feld, das EDI-Element (Segment und Position, zum Beispiel `BIG02`), das seinen Wert üblicherweise liefert, und eine kurze Beschreibung. Zeilen, die mit „noch nicht zugeordnet“ markiert sind, haben in der Referenz kein Quellelement. Verwenden Sie die Tabellen, wenn Sie die Transformation und die Extraktionspfade für einen EDI-Dokumenttyp vorbereiten oder prüfen; wie EDI konfiguriert wird, steht unter [EDI-Einstellungen](../README.md).

So finden Sie die Zuordnungshierarchie in der aktuellen Anwendung:

1. Öffnen Sie **Einstellungen → Dokumenttypen** und suchen Sie den Dokumenttyp, den Sie für das elektronische Dokument verwenden, zum Beispiel **Rechnung**.
2. Wählen Sie **E-Doc** auf der Karte dieses Dokumenttyps. Die nächste Ansicht gruppiert die verfügbaren Zuordnungsteile nach dem Format des elektronischen Dokuments.
3. Suchen Sie **EDI** in der Formatliste und klappen Sie die Gruppe auf. Die abgebildete Hierarchie enthält **Structure Descriptor**, **Transformation**, **Preview** und **Extraction Paths**. Die Spalten zeigen Name, Status, Typ, Version und Datum der letzten Änderung jedes Teils.

<figure><img src="../../../../../../../.gitbook/assets/dbdc226228-invoice-card-en-20261030.png" alt="Karte des Dokumenttyps Rechnung mit dem Link E-Doc in der Fußzeile (englische Oberfläche)"><figcaption><em>Abbildung · Englisch</em> — Wählen Sie E-Doc auf der Karte des betreffenden Dokumenttyps. Dieses Beispiel verwendet Rechnung.</figcaption></figure>

<figure><img src="../../../../../../../.gitbook/assets/dbdc228-edi-hierarchy-en-20261030.png" alt="Aufgeklappte EDI-Zuordnungsgruppe mit Structure Descriptor, Transformation, Preview und Extraction Paths, mit den Typen JSON und XSLT (englische Oberfläche)"><figcaption><em>Abbildung · Englisch</em> — Die aufgeklappte EDI-Gruppe. Die Spalte Status zeigt, ob eine Datei die Standardversion oder eine benutzerdefinierte Version Ihrer Organisation ist.</figcaption></figure>

Öffnen Sie die Seite für den Nachrichtentyp, mit dem Sie arbeiten:

* [EDI 810 (Rechnung) – Zuordnung](edi-810-invoice-mapping.md)
* [EDI 850 (Bestellung) – Zuordnung](edi-850-purchase-order-mapping.md)
* [EDI 855 (Bestellbestätigung) – Zuordnung](edi-855-purchase-order-acknowledgement-mapping.md)
* [EDI 856 (Versandanzeige) – Zuordnung](edi-856-advance-shipment-notice-mapping.md)

Die Tabellen sind beispielhaft. Prüfen Sie jede Zuordnung anhand der Implementierungsanleitung Ihres Partners und testen Sie mit einer repräsentativen Datei, bevor Sie sich darauf verlassen.
