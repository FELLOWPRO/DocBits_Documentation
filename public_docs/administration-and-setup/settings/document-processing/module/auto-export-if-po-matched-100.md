# Automatischer Export bei vollständiger Bestellübereinstimmung

## Überblick

Der Schalter **Automatischer Export, wenn PO zu 100% übereinstimmt** legt fest, ob der **Auto Match** im Bildschirm für den Bestellabgleich die Rechnung auch exportieren darf. Es ist ein organisationsweiter Schalter, der ausgeschaltet ist, bis Sie ihn einschalten. Die Bestellung dient nur als Vergleichsgrundlage; diese Einstellung exportiert nicht die Bestellung selbst.

## Was bewirkt sie?

Ist der Schalter **eingeschaltet**, startet das Öffnen des Bildschirms für den Bestellabgleich einer Rechnung (über die Schaltfläche **PO** im Validierungsbildschirm oder über das Dashboard) den Abgleich automatisch. Ist das Ergebnis ein vollständiger Abgleich (oder der Status „keine abgleichbaren Bestellpositionen“) und steht kein Betrag aus, exportiert DocBits die Rechnung sofort, ohne einen weiteren Klick. Ist der Schalter **ausgeschaltet**, wird durch diese Aktion nichts exportiert; der Benutzer prüft den Abgleich und exportiert manuell. Die Prüfung wird auch auf dem Server durchgesetzt: Eine Exportanfrage, die sich auf den automatischen Abgleich stützt, wird abgelehnt, solange der Schalter ausgeschaltet ist.

Der Schalter ändert den automatischen Export beim Import oder in einem DocFlow-Workflow **nicht**. Dort entscheiden das Ergebnis des Bestellabgleichs und die Einstellungen des Dokumenttyps. Für einen Dokumenttyp ist die Berechtigung **Auto Match and Export permission** (Dokumenttyp **More settings → Purchase Order**) eine zweite Kontrolle für diese Aktion; prüfen Sie daher beide, wenn eine Rechnung nicht wie erwartet exportiert wird.

{% hint style="warning" %}
Ist diese Option eingeschaltet, werden Rechnungen, die die Bedingungen erfüllen, ohne weitere manuelle Prüfung des Bestellabgleichs exportiert. Stellen Sie sicher, dass Ihre Abgleichskriterien zuverlässig sind, bevor Sie sie aktivieren. Die Einstellung ist ausgeschaltet, solange Sie sie nicht einschalten.
{% endhint %}

## Vorteile

Weniger manuelle Schritte für Rechnungen, die vollständig zu ihrer Bestellung passen: Abgleich und Export erfolgen in einer Aktion.

## Verwendung

1. **Funktion aktivieren:**
   * Öffnen Sie **Einstellungen** → **Module** → **Bestellung & Finanzen** → **Bestellung** (Seitenleistengruppe **Dokumentenverarbeitung**). Nur Administratoren können diese Seite öffnen.
   * Aktivieren Sie **Automatischer Export, wenn PO zu 100% übereinstimmt** mit dem Schalter. Er wird sofort gespeichert; es gibt keine Schaltfläche **Speichern**.

<figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-de.png" alt="Die Seite Bestellung &amp; Finanzen mit der geöffneten Karte Bestellung; Automatischer Export, wenn PO zu 100% übereinstimmt ist der erste Schalter."><figcaption><p><strong>Automatischer Export, wenn PO zu 100% übereinstimmt</strong> ist der erste Schalter der Karte Bestellung.</p></figcaption></figure>

2. **Verarbeitung überwachen:**
   * Öffnen Sie den Bildschirm für den Bestellabgleich einer Rechnung und prüfen Sie Abgleich- und Exportstatus.
   * Wird sie trotz 100-%-Übereinstimmung nicht exportiert, prüfen Sie die Exportkonfiguration des Dokumenttyps, die **Auto Match and Export permission** und offene Aufgaben.
3. **Konfiguration prüfen:**
   * Kontrollieren Sie, ob Abgleichskriterien und Exporteinstellungen den vorgesehenen Workflow abbilden.
   * Prüfen Sie exportierte Rechnungen und Ausnahmen regelmäßig.

## Einsatzbereiche

Die Funktion eignet sich für hohe Mengen routinemäßiger Einkäufe mit konsistenten Mengen und Preisen, zum Beispiel wiederkehrende Lieferungen derselben Lieferanten, wenn vollständig abgeglichene Rechnungen ohne weitere Prüfung exportiert werden sollen. Der Schalter ist für einen Finanzadministrator gedacht, der den Regeln des Bestellabgleichs vertraut.

**Passende Anleitungen** · [Modul](README.md)
