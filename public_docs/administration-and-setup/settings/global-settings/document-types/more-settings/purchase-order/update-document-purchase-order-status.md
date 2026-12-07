# Aktualisieren des Dokuments Bestellstatus

**Dokumentstatus für Einkaufsbestellung aktualisieren** hält den im Dashboard angezeigten Bestellstatus mit der Bestellung synchron. Ändert sich der Status der verknüpften Bestellung, ändert sich der **PO-Status** des Dokuments mit, sodass Benutzer im Dashboard sehen, ob die Bestellung noch offen, eingegangen oder geschlossen ist, ohne das Dokument zu öffnen.

Der Schalter wird je Dokumenttyp eingerichtet. Damit der PO-Status im Dashboard sichtbar ist, muss das Feld außerdem verfügbar und als Spalte sichtbar sein.

Sie benötigen Administratorzugriff, um die Dokumenttyp-Einstellungen zu bearbeiten. Eine Bestellung muss mit dem Dokument verknüpft sein, bevor ihr Status aktualisiert werden kann.

## Einstellung einschalten

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Suchen Sie den Dokumententyp der mit Bestellungen verknüpften Dokumente, zum Beispiel **Rechnung**, und wählen Sie das Zahnrad-Symbol auf seiner Karte, um **Weitere Einstellungen** zu öffnen.
3. Klappen Sie **Bestellung** auf. Finden Sie **Dokumentstatus für Einkaufsbestellung aktualisieren** und schalten Sie ihn ein. Das Hilfe-Symbol daneben erklärt die Option in der Anwendung. 

<figure><img src="../../../../../../.gitbook/assets/update-document-purchase-order-status-document-types-de-20261011.png" alt="Dokumenttypen-Seite mit der Rechnung-Karte und ihrem Zahnrad-Symbol für Weitere Einstellungen"><figcaption>Öffnen Sie die Einstellungen des Dokumenttyps, den Sie verwenden.</figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/update-document-purchase-order-status-po-settings-de-20261011.png" alt="Abschnitt Bestellung der Weitere-Einstellungen-Seite mit dem Schalter Dokumentstatus für Einkaufsbestellung aktualisieren"><figcaption>Der Statusaktualisierungs-Schalter in den Bestellung-Einstellungen.</figcaption></figure>

## PO-Status im Dashboard anzeigen

1. Kehren Sie zum Dashboard zurück und wählen Sie das Zahnrad-Symbol über der Dokumententabelle.
2. Öffnen Sie im Menü **Erweiterte Einstellungen** die **Einstellungen für Spalten**.
3. Wählen Sie **Feld aus Dokumenttyp hinzufügen**, wählen Sie den Dokumententyp und suchen Sie nach **PO-Status**. Wenn das Feld verfügbar ist, wählen Sie es aus, wählen Sie **Zu sichtbaren Spalten hinzufügen** und danach **Fertig**.

Das Spaltendialog-Fenster enthält **Unsichtbare Spalten** und **Sichtbare Spalten**. Mit den Pfeilen verschieben Sie eine ausgewählte Spalte zwischen beiden Listen. Die vollständige Spaltenanleitung finden Sie unter [Dokumentspalten ändern](../../../../../../end-user-and-partner-section/end-user-section/dashboard/change-document-columns.md). Wenn das PO-Status-Feld für den gewählten Typ fehlt, bitten Sie einen Administrator, das Feld und die Lookup-Konfiguration zu prüfen; der Anzeige-Schalter allein erzeugt kein fehlendes Feld.

<figure><img src="../../../../../../.gitbook/assets/update-document-purchase-order-status-dashboard-columns-de-20261011.png" alt="Dialog Einstellungen für Spalten im Dashboard mit Unsichtbare Spalten, Sichtbare Spalten und Feld aus Dokumenttyp hinzufügen"><figcaption>Legen Sie fest, welche Spalten im Dashboard erscheinen.</figcaption></figure>

## Lookup für die Bestellung prüfen

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Felder → Stammdaten-Einstellungen**, klappen Sie **Stammdaten** und dann **Order Header Lookup** auf. Prüfen Sie, dass die nötige PO-Feldzuordnung existiert und der relevante Lookup **Auto-Trigger** hat, wenn ein automatischer Lookup nötig ist. Das Bild unten zeigt die Konfigurationsliste. Ein rotes Kreuz bedeutet, dass **Auto-Trigger** für diese Zeile ausgeschaltet ist.

<figure><img src="../../../../../../.gitbook/assets/update-document-purchase-order-status-lookup-po-header-de-20261011.png" alt="Order-Header-Lookup-Konfiguration mit Suchbar- und Auto-Trigger-Status für jedes Feld"><figcaption>Prüfen Sie die tatsächlichen Lookup-Zeilen des Dokumenttyps.</figcaption></figure>

Hilfe zum Einrichten eines Lookups finden Sie unter [Fuzzy Data Konfiguration mit Masterdaten](../../../../../setup/document-types/fuzzy-data-configuration-with-master-data.md).

## Mit einem bekannten Dokument prüfen

Verwenden Sie ein Dokument, das bereits mit einer Testbestellung verknüpft ist. Ändern Sie den Status dieser Bestellung über Ihren normalen Prozess, aktualisieren Sie das Dashboard und prüfen Sie die Spalte **PO-Status** des Dokuments. Wenn der Status sich nicht aktualisiert, prüfen Sie die PO-Verknüpfung des Dokuments, die Lookup-Konfiguration und ob das passende Feld zum Dashboard hinzugefügt wurde.
