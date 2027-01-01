# Bestellung

Im Abschnitt **Bestellung** legen Sie für jeden Dokumenttyp fest, wie DocBits die Dokumente mit Bestellungen abgleicht.

So finden Sie zum Beispiel die Einstellungen für eine Rechnung:

1. Öffnen Sie **Einstellungen → Dokumenttypen**.
2. Wählen Sie auf der Karte **Rechnung** oben rechts das Zahnrad **Weitere Einstellungen**.
3. Klappen Sie **Bestellung** auf, um die Regeln für Abgleich und Validierung zu prüfen.

<figure><img src="../../../../../../.gitbook/assets/doc-type-invoice-0101-de.png" alt="Karte „Rechnung“ mit dem Zahnrad „Weitere Einstellungen“ oben rechts" width="800"><figcaption><p>Über das Zahnrad öffnen Sie die Einstellungen für diesen Dokumenttyp.</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/doc-type-po-0101-de.png" alt="Eingeklappter Abschnitt „Bestellung“ mit der Beschreibung „PO-Abgleich &amp; Validierung“" width="800"><figcaption><p>Klicken Sie auf „Bestellung“, um die Abgleichoptionen anzuzeigen.</p></figcaption></figure>

Beginnen Sie mit den Abgleichregeln und Toleranzen und passen Sie dann das Verhalten rund um Abgleich und Export an:

* [Regeln für die Übereinstimmung von Bestellungen](purchase-order-matching-rules.md) und [Einstellungen zur Toleranz von Bestellungen / Zusätzliche Toleranz für Bestellungen](purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) legen fest, wie Rechnungs- und Bestellzeilen verglichen werden.
* [Optionen für Auto Match & Export](auto-match-and-export-options.md), [Export nicht übereinstimmender PO-Zeilen](export-not-matched-po-lines.md) und [Alternativer Export](alternate-export.md) behandeln, was nach einem Abgleich geschieht.
* [Exportmenge in Basismaßeinheit](export-quantity-in-base-unit-of-measure.md) rechnet die exportierte Menge und den Stückpreis für den Infor ERP / SAP-Export in die Basismaßeinheit um.
* [Auftragstabelle im Layout-Builder](po-table-in-layout-builder.md), [Verbrauchter PO-Zeilenstatus](consumed-po-line-status.md) und [PO-Stückpreis berechnen](calculate-po-unit-price.md) ändern, was Benutzer in der Abgleichansicht sehen.
* [Automatische Prüfung auf PO-Aktualisierungen](auto-check-for-po-updates.md), [PO-Deaktivierungsstatus](purchase-order-disable-statuses.md) und [Aktualisieren des Dokuments Bestellstatus](update-document-purchase-order-status.md) steuern, wie Bestelldaten und Status aktuell gehalten werden.
* [Lieferantenartikelnummer-Zuordnung - Admin-Dokumentation](supplier-item-number-map-admin-documentation.md) und die allgemeine Seite [Bestellung](purchase-order.md) liefern weiteren Hintergrund.

Einstellungen können Live-Dokumente betreffen. Prüfen Sie Änderungen mit einem Testdokument, bevor Sie sie in der Produktion speichern.

Diese Übersicht zeigt, wo die Einstellungen zu finden sind. Sie prüft keinen abgeschlossenen PO-Abgleich und keinen Export.
