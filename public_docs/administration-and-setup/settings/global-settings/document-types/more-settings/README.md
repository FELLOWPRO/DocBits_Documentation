# Weitere Einstellungen

## Übersicht

Unter **Weitere Einstellungen** finden Sie die Optionen, die zu einem einzelnen Dokumenttyp gehören, zum Beispiel zur Rechnung. Eine Einstellung, die Sie hier aktivieren, gilt nur für diesen Dokumenttyp. Die Seite besteht aus einklappbaren Karten, eine pro Thema. Öffnen Sie eine Karte, um ihre Einstellungen zu sehen.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-overview-20261207-de.png" alt="Die Seite Weitere Einstellungen des Dokumenttyps Rechnung mit elf eingeklappten Karten: Bestellung, Layouts verwalten, Benutzerdefinierte Validierungsregeln, Transformationsregeln, Genehmigung & Ablehnung, Vertex Tax Verifizierung, E-Rechnung Validierung, Tabelle Extraktion, Bestätigung des Gesamtbetrags, Einstellungen exportieren und Duplikaterkennung"><figcaption><p>Die Karten der Seite Weitere Einstellungen, alle eingeklappt.</p></figcaption></figure>

## Zugriff

1. Navigieren Sie zu **Einstellungen** → **Dokumentenverarbeitung** → **Dokumenttypen**.
2. Wählen Sie auf der Karte des Dokumenttyps das **Zahnrad-Symbol** (**Weitere Einstellungen**).

Die Brotkrümelnavigation oben auf der Seite zeigt den Pfad zu **Weitere Einstellungen**. Welche Karten Sie sehen, hängt vom Dokumenttyp ab: **Vertex Tax Verifizierung** und **E-Rechnung Validierung** erscheinen nur für die Rechnung, **Bestätigung des Gesamtbetrags** für Rechnung, Auftragsbestätigung, Gutschrift und Kundenaufträge, und die zusätzlichen Schalter der **Duplikaterkennung** nur für die Rechnung. Die Links **Manage Validation Rules** und **Manage Transformation Rules** erscheinen nur, solange der jeweilige Schalter eingeschaltet ist. Der Einstellungs-Assistent rechts auf der Seite erklärt die Einstellungen der geöffneten Karte.

| Karte | Was Sie dort einstellen |
| ----- | ----------------------- |
| [Bestellung](./#bestellung) | PO-Abgleich, Toleranzen, Export von PO-Positionen, Lieferantenartikelnummern |
| [Layouts verwalten](./#layouts-verwalten-benutzerdefinierte-validierungsregeln-und-transformationsregeln) | Schalter für die Übersicht Layouts verwalten |
| [Benutzerdefinierte Validierungsregeln](./#layouts-verwalten-benutzerdefinierte-validierungsregeln-und-transformationsregeln) | Ihre eigenen Validierungsregeln für diesen Dokumenttyp |
| [Transformationsregeln](./#layouts-verwalten-benutzerdefinierte-validierungsregeln-und-transformationsregeln) | Regeln, die einen Wert lesen, schrittweise ändern und zurückschreiben |
| [Genehmigung & Ablehnung](./#genehmigung-und-ablehnung) | Genehmigungsworkflow sowie die Formulare "In Prüfung" und "Ablehnen" |
| [Vertex Tax Verifizierung](vertex-tax-verification.md) | Das Formular für die Vertex-Steuerprüfung gestalten |
| [E-Rechnung Validierung](./#e-rechnung-validierung) | Validierung von XRechnung-, ZUGFeRD- und Factur-X-Rechnungen |
| [Tabelle Extraktion](./#tabelle-extraktion) | Validierung extrahierter Tabellen überspringen |
| [Bestätigung des Gesamtbetrags](total-amount-validation.md) | Toleranz für die Prüfung des Gesamtbetrags |
| [Einstellungen exportieren](./#einstellungen-exportieren) | Mehrere Exportkonfigurationen, PDF-Format, alternativer Export |
| [Duplikaterkennung](./#duplikaterkennung) | Doppelte Dokumente erkennen und blockieren |

## Bestellung

Die Karte **Bestellung** (**PO-Abgleich & Validierung**) steuert, wie Dokumente dieses Typs mit Bestellungen abgeglichen werden.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-card-20261207-de.png" alt="Die geöffnete Karte Bestellung mit den Schaltern Bestellung, PO-Match serverseitig mit PO-Abgleichsregeln konfigurieren, PO-Tabelle im Layout-Builder, Automatische Prüfung auf PO-Aktualisierungen, Nur passende Bestellpositionen, Vorauszahlung vor Wareneingang ermöglichen und den Toleranzeinstellungen darunter"><figcaption><p>Die Karte Bestellung mit ihren Optionen.</p></figcaption></figure>

* [**Bestellung**](purchase-order/purchase-order.md): Schaltet um, ob der Beleg im Bildschirm für den Bestellabgleich verarbeitet wird. Sie können auch angeben, auf welcher Menge der Abgleich basiert.
* [**PO-Match serverseitig**](purchase-order/purchase-order-matching-rules.md): Gleicht mit dem konfigurierbaren Regelwerk ab. **PO-Abgleichsregeln konfigurieren** öffnet die [Regelseite](purchase-order/purchase-order-matching-rules.md).
* [**PO-Tabelle im Layout-Builder**](purchase-order/po-table-in-layout-builder.md): Ermöglicht die Einbindung von Bestelltabellen in den Layout-Builder für angepasste Dokumentlayouts.
* [**Automatische Prüfung auf PO-Aktualisierungen**](purchase-order/auto-check-for-po-updates.md): Zeigt im Bildschirm für den Bestellabgleich einen visuellen Indikator an, wenn eine Bestellung aktualisiert wurde, und fordert die Benutzer auf, die Daten zu aktualisieren.
* **Automatische Aktualisierung der PO-Daten**: Aktualisiert die PO-Daten automatisch, wenn neue Daten verfügbar sind. Dieser Schalter gehört zu **Automatische Prüfung auf PO-Aktualisierungen**.
* [**Status der verbrauchten Bestellposition**](purchase-order/consumed-po-line-status.md): Versieht die Bestellpositionen im Abgleichbildschirm mit einer Farbcodierung.
* [**Berechnung des PO-Einzelpreises**](purchase-order/calculate-po-unit-price.md): Berechnet den PO-Einzelpreis anhand des Nettobetrags und der Menge, anstatt ihn zu extrahieren.
* [**Nicht übereinstimmende PO-Zeilen exportieren**](purchase-order/export-not-matched-po-lines.md): Wenn deaktiviert, werden nur abgeglichene Positionen exportiert. Wenn aktiviert, werden alle Bestellpositionen exportiert, auch wenn sie nicht abgeglichen wurden.
* **Bereits übereinstimmende Zeilen ignorieren**: Überspringt Positionen, die bereits abgeglichen wurden, bei einem neuen Abgleichprozess.
* [**Dokumentstatus für Einkaufsbestellung aktualisieren**](purchase-order/update-document-purchase-order-status.md): Aktualisiert die Spalte "PO-Status" auf dem Dashboard, sobald sich der Status der Bestellung ändert.
* [**Automatischen Export für nicht abgleichbare Bestellpositionen zulassen**, **Automatische Zuordnung & Export sichtbar für** und **Verwenden Sie den Nettobetrag der Zeilen für den angezeigten Gesamtbetrag.**](purchase-order/auto-match-and-export-options.md): Legen fest, wer die Verknüpfungen für Auto Match & Export sieht und welche Dokumente automatisch exportiert werden dürfen.
* [**Matchable PO lines only**](purchase-order/purchase-order.md): Lädt nur die Bestellpositionen, die noch abgeglichen werden können. Benutzer können im Bildschirm für den Bestellabgleich alle Positionen anzeigen. Der Schalter erscheint, wenn **Bestellung** und **PO-Match serverseitig** eingeschaltet sind, und er hat keine Wirkung, solange **Nicht übereinstimmende PO-Zeilen exportieren** oder **Allow pre-payment before goods receipt** eingeschaltet ist, weil diese alle Bestellpositionen brauchen.
* [**Allow pre-payment before goods receipt**](purchase-order/purchase-order.md#pre-payment-before-goods-receipt): Gleicht eine Rechnung mit der bestellten statt mit der gelieferten Menge ab. Er erscheint nur für die Rechnung, bei eingeschalteter **Bestellung** und der abgeglichenen Menge **Received Quantity**.
* [**Export quantity in base unit of measure**](purchase-order/export-quantity-in-base-unit-of-measure.md): Rechnet die exportierte Menge und den Einzelpreis abgeglichener Positionen in die Basismengeneinheit der Bestellposition um.

### Die Abgleichsregeln als Diagramm ansehen

DocBits kann das aktive PO-Abgleichsregelwerk als Flussdiagramm zeichnen, sodass Sie sehen, in welcher Reihenfolge die Regeln versucht werden und wo der Abgleich endet. Schalten Sie **PO-Match serverseitig** ein, klicken Sie auf **PO-Abgleichsregeln konfigurieren** und dann auf **Regelwerk als Diagramm**. Das Diagramm, seine Stufen und ein durchgerechnetes Beispiel beschreibt die Seite [Regeln für die Übereinstimmung von Bestellungen](purchase-order/purchase-order-matching-rules.md#rule-set-as-a-diagram). Den Pfad, den ein einzelnes Dokument genommen hat, finden Sie unter [Touchless Intelligence: Bestellabgleich-Diagnose](../../../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### PO-Toleranzeinstellung

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-tolerance-de.png" alt="Der Block PO-Toleranzeinstellung mit Mengen- und Einzelpreistoleranz"><figcaption><p>Toleranz für Menge und Einzelpreis.</p></figcaption></figure>

Die [**PO-Toleranzeinstellung**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) ist ein Schalter. Ist er eingeschaltet, legen Sie Toleranzstufen für Menge und Einzelpreis fest, damit geringfügige Abweichungen nicht als Nichtübereinstimmung markiert werden. Für jeden Wert wählen Sie den Betrag und die Einheit, entweder einen absoluten **Wert** oder einen Prozentsatz (**%**). Ein Prozentsatz muss zwischen 1 und 100 liegen. Der Block enthält außerdem die [**Zusätzliche PO-Toleranzeinstellung**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md#einstellung-zur-konfiguration-zusatzlicher-bestelltoleranzeinstellungen) für Fracht, Gebühren und Steuern sowie den [**PO-Deaktivierungsstatus**](purchase-order/purchase-order-disable-statuses.md).

{% hint style="info" %}
Wenn der Schalter **PO-Toleranzeinstellung** eingeschaltet ist, stammen die Toleranzen für Einzelpreis und Menge aus diesen Dokumenttyp-Einstellungen und nicht aus dem Regelwerk. Das Regeldiagramm auf der [Seite zu den PO-Abgleichsregeln](purchase-order/purchase-order-matching-rules.md) zeigt in diesem Fall einen Hinweis an.
{% endhint %}

### Lieferantenartikelnummernkarte

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map-de.png" alt="Die Tabelle der Lieferantenartikelnummernkarte"><figcaption><p>Die Lieferantenartikelnummernkarte.</p></figcaption></figure>

Die [**Lieferantenartikelnummernkarte**](purchase-order/supplier-item-number-map-admin-documentation.md) ordnet Lieferantenartikelnummern Ihren internen Artikelnummern zu, sodass Positionen auch dann übereinstimmen, wenn der Lieferant eigene Nummern verwendet. Suchen Sie nach Spalte, um einen Eintrag zu finden.

## Layouts verwalten, Benutzerdefinierte Validierungsregeln und Transformationsregeln

Drei Karten befinden sich direkt unter der Karte Bestellung:

* **Layouts verwalten** schaltet die Übersicht Layouts verwalten für diesen Dokumenttyp ein. Siehe den [Layout Manager](../layout-manager/README.md).
* **Benutzerdefinierte Validierungsregeln** schaltet Ihre eigenen Validierungsregeln ein. **Validierungsregeln verwalten** öffnet sie. Siehe [Benutzerdefinierte Validierungsregeln](../custom-validation-rules.md).
* **Transformationsregeln** schaltet die Transformationsregeln ein. **Transformationsregeln verwalten** öffnet sie. Siehe [Transformationsregeln](../transformation-rules/).

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-rule-toggles-de.png" alt="Die Karten Layouts verwalten, Benutzerdefinierte Validierungsregeln und Transformationsregeln"><figcaption><p>Die drei Karten mit ihren Schaltern.</p></figcaption></figure>

## Genehmigung und Ablehnung

Die Karte **Genehmigung & Ablehnung** enthält den Genehmigungsworkflow und die Formulare, die Benutzer sehen, wenn sie ein Dokument prüfen oder ablehnen.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-approval-20261207-de.png" alt="Die geöffnete Karte Genehmigung & Ablehnung mit eingeschalteter Ersten Genehmigung und den Optionen Vor dem Export genehmigen V2, Zweite Genehmigung, Genehmigungsstempel, Genehmigungsverlauf, Entwerfen des Überprüfungsformulars und Entwerfen Sie das Ablehnungsformular"><figcaption><p>Die Karte Genehmigung &#x26; Ablehnung.</p></figcaption></figure>

* **Erste Genehmigung**: Dokumente müssen genehmigt werden, bevor sie exportiert werden können. bis dahin warten sie auf einen Prüfer. **Design-Genehmigungsformular** öffnet den **Layout Builder** für den Genehmigungsbildschirm. Stellen Sie sicher, dass Prüfer und Berechtigungen vorhanden sind, bevor Sie die Option einschalten.
* **Vor dem Export genehmigen V2**: Aktiviert Approval V2, das dynamische Felder anstelle statischer Felder unterstützt. Er erscheint nur, solange **Erste Genehmigung** eingeschaltet ist.
* **Zweite Genehmigung**: Fügt eine zusätzliche Genehmigungsebene hinzu.
* [**Genehmigungsstempel**](approval/approval-stamp.md): Fügt dem Dokument einen Stempel hinzu, wenn es genehmigt wird.
* [**Genehmigungsverlauf**](approval/approval-history.md): Zeigt den Genehmigungsverlauf im Genehmigungsbildschirm und in der Feldvalidierung an.
* **Entwerfen des Überprüfungsformulars**: Konfiguriert das Layout des Prüfformulars mit dem **Layout Builder**.
* **Entwerfen Sie das Ablehnungsformular**: Konfiguriert das Layout des Ablehnungsformulars mit dem **Layout Builder**.

Zum **Layout Builder** siehe den [Layout Manager](../layout-manager/README.md).

## Vertex Tax Verifizierung

Erweitern Sie für den Dokumenttyp Rechnung die Karte **Vertex Tax Verifizierung** und öffnen Sie mit **Steuerprüfung für Design Vertex** den Layout Builder für das Verifizierungsformular. Das Formular legt die Felder fest, die neben dem Vergleich von Verkäufersteuer und Vertex-Steuer angezeigt werden.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-vertex-tax-verification-de.png" alt="Die Karte Vertex Tax Verifizierung des Dokumenttyps Rechnung mit dem Link zum Entwerfen"><figcaption><p>Die Karte Vertex Tax Verifizierung in den Weiteren Einstellungen der Rechnung.</p></figcaption></figure>

Der Schalter **Vertex Tax Integration** befindet sich unter **Einstellungen → Third-party integrations → Vertex Tax** (die Karte **Vertex Tax Integration** unter **Einstellungen → Modul → Order & Finance** verweist nur dorthin). Siehe [Vertex Tax Verifizierung](vertex-tax-verification.md) für die Einrichtung der Integration, den Auslöser **Before Export** oder **Before Approval**, die Toleranzeinstellungen und den Ergebnisbildschirm der Verifizierung.

## E-Rechnung Validierung

Die Karte **E-Rechnung Validierung** schaltet die Validierung eingehender E-Rechnungen ein und legt fest, ob der Lieferant benachrichtigt wird, wenn eine Rechnung abgelehnt wird. Verwenden Sie sie, wenn Sie E-Rechnungen erhalten und ungültige bei Eingang abfangen möchten; die Benachrichtigung des Lieferanten ist optional, prüfen Sie daher, ob Ihre Lieferanten solche Nachrichten erhalten sollen, bevor Sie sie einschalten. Siehe [E-Rechnung Validierung](../../../document-processing/e-documents/validation-rules/README.md).

## Tabelle Extraktion

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-table-extraction-de.png" alt="Die Karte Tabelle Extraktion"><figcaption><p>Die Karte Tabelle Extraktion.</p></figcaption></figure>

* **Tabellenvalidierung überspringen**: Umgeht die Standardvalidierung von Tabellendaten. Bei eingeschaltetem Schalter wird die Tabelle weiterhin geprüft, das Ergebnis gilt aber immer als gültig, sodass extrahierte Tabellenzeilen nie als ungültig gemeldet werden. DocBits wird dadurch nicht schneller. Das Überspringen der Validierung senkt den Schutz vor falsch extrahierten Zeilen; verwenden Sie es daher nur für Dokumenttypen, bei denen der Tabelleninhalt anderweitig geprüft wird.

## Bestätigung des Gesamtbetrags

Die Karte **Bestätigung des Gesamtbetrags** legt fest, wie streng der berechnete Gesamtbetrag eines Dokuments mit dem extrahierten verglichen wird: eine exakte Übereinstimmung oder eine Toleranz als Betrag oder Prozentsatz. Die Karte wird für Rechnung, Auftragsbestätigung, Gutschrift und Kundenaufträge angezeigt. Siehe [Validierung des Gesamtbetrags](total-amount-validation.md).

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-total-amount-20261207-de.png" alt="Die geöffnete Karte Bestätigung des Gesamtbetrags mit eingeschaltetem Schalter Gewähren Sie eine Toleranz für den Gesamtbetrag und den Feldern Maximale Differenz und Einheit"><figcaption><p>Die Karte Bestätigung des Gesamtbetrags mit eingeschalteter Toleranz.</p></figcaption></figure>

## Einstellungen exportieren

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-export-20261207-de.png" alt="Die Karte Einstellungen exportieren"><figcaption><p>Die Karte Einstellungen exportieren.</p></figcaption></figure>

* **Mehrfachexport**: Erlaubt mehr als eine Exportkonfiguration für den Dokumenttyp. Er ist standardmäßig ausgeschaltet; ohne ihn wird eine zweite Exportkonfiguration für denselben Dokumenttyp abgelehnt. Verwenden Sie ihn bewusst: Mehrere Konfigurationen, die in dasselbe ERP exportieren, können zu Doppelbuchungen führen.
* **PDF-Format exportieren**: **Dateiformat exportieren** legt das PDF-Format fest, das beim Export von Dokumenten verwendet wird, zum Beispiel **Originaldokument**.
* [**Alternativer Export**](purchase-order/alternate-export.md): Richtet einen alternativen Export für einen ausgewählten Dokumentstatus ein. Wählen Sie den **Status** und die **Exportkonfiguration**, die dafür ausgeführt wird, und schalten Sie die Einstellung dann ein.

## Duplikaterkennung

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-duplicate-detection-de.png" alt="Die Karte Duplikaterkennung"><figcaption><p>Die Karte Duplikaterkennung.</p></figcaption></figure>

Die Karte enthält **Erkennung von doppelten Dokumenten** mit den Feldern, die festlegen, was als Duplikat gilt, und dem Intervall, in dem Dokumente verglichen werden, sowie die Optionen **Erkennung doppelter Rechnungen**, **Export doppelter Dokumente blockieren** und **Steuerfreie Zeile ignorieren**. Alle drei tragen die Kennzeichnung **Empfohlen**. **Steuerfreie Zeile ignorieren** ist standardmäßig eingeschaltet. Siehe [Erkennung doppelter Belege](duplicate-document-handling.md), wie ein markiertes Dokument behandelt wird.
