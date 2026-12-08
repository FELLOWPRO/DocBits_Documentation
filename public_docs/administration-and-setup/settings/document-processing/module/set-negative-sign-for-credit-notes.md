# Negatives Vorzeichen für Gutschriften setzen

### Überblick

Die Einstellung **Set Negative Sign For Credit Notes** stellt sicher, dass **Gutschriften** mit **negativen Beträgen** gespeichert werden. Eine Gutschrift storniert oder erstattet einen Teil einer Rechnung, daher sollten ihre Werte in der Buchhaltung die Summen verringern — also negativ sein. Wenn diese Einstellung aktiviert ist, setzt DocBits dieses negative Vorzeichen automatisch.

Wurde die Einstellung für Ihre Organisation nie gespeichert, behandelt DocBits die Verarbeitung so, als wäre sie **eingeschaltet**. Der Schalter auf der Seite kann dennoch als ausgeschaltet angezeigt werden, bis Sie ihn selbst setzen. Wenn die Vorzeichenbehandlung für Ihre Buchhaltung wichtig ist, setzen Sie den Schalter ausdrücklich.

### Was bewirkt die Einstellung?

Hat ein Dokument den Rechnungstyp **credit note** (Gutschrift), macht DocBits dessen Beträge bei der Verarbeitung automatisch negativ. Betroffen sind die Geldfelder, darunter Nettobeträge, Steuerbeträge und Summen (z. B. Nettobetrag, Steuerbetrag, Gesamtsteuerbetrag, Gesamtnettobetrag und Gesamtbetrag).

* **Aktiviert** — Hat ein Dokument den Rechnungstyp **credit note**, werden seine Beträge negativ gemacht (z. B. wird aus `150,00` der Wert `-150,00`). Wird der Rechnungstyp wieder auf **invoice** geändert, stellt DocBits positive Beträge wieder her, sodass ein falsch klassifiziertes Dokument keine veralteten Minuszeichen behält.
* **Deaktiviert** — Die Beträge bleiben genau so, wie sie aus dem Dokument ausgelesen wurden, ohne Vorzeichenänderung.

{% hint style="info" %}
Die Regel gilt für Dokumente des Dokumenttyps Invoice und hängt vom Wert des Feldes Rechnungstyp ab (Wert **credit note** oder **invoice**). Dokumente ohne erkannten Rechnungstyp bleiben unverändert.
{% endhint %}

### Vorteile

* **Korrekte Buchhaltung**: Gutschriften verringern Salden, daher sind negative Werte das, was Ihre Buchhaltungs- und ERP-Systeme erwarten.
* **Keine manuelle Bearbeitung**: Ihr Team muss das Vorzeichen nicht bei jeder Gutschrift von Hand ändern.
* **Einheitlichkeit**: Jede Gutschrift wird organisationsweit gleich behandelt.

### Verwendung

1. Gehen Sie zu **Einstellungen**.
2. Wählen Sie **Dokumentenverarbeitung**.
3. Wählen Sie **Modul** und öffnen Sie **Document Integration**.
4. Öffnen Sie den Abschnitt **Document Type**.
5. Finden Sie **Set Negative Sign For Credit Notes** und schalten Sie den Schalter ein oder aus.

### Wann diese Funktion nutzen

* **Aktiviert lassen**, wenn Ihr Buchhaltungs- oder ERP-System erwartet, dass Gutschriften mit negativen Beträgen ankommen. Risiko: Die Einstellung ändert die gebuchten Beträge; prüfen Sie daher den Rechnungstyp Ihrer Dokumente, bevor Sie sie ändern.
* **Deaktivieren** Sie sie nur, wenn Ihr nachgelagertes System das Vorzeichen bereits selbst handhabt oder Gutschriftsbeträge positiv bleiben sollen.

## Falscher Dokumenttyp?

Diese Einstellung setzt eine korrekte Klassifizierung als Gutschrift voraus. Wenn ein eDoc als Invoice gespeichert wird, prüfen Sie zuerst die Transformation, Extraction Paths und spätere Skripte. Folgen Sie der [Anleitung zur Fehlerbehebung bei der Klassifizierung](../../global-settings/document-types/edi/credit-note-recognized-as-invoice.md), bevor Sie Vorzeichen ändern oder vorhandene Dokumente neu starten.
