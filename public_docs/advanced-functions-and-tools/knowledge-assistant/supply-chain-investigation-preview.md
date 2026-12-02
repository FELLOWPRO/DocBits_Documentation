# Lieferkettenfälle im Chat untersuchen (Vorschau)

Warum wird eine Rechnung nicht bezahlt? Warum passt ein Wareneingang nicht zur Rechnung? Wohin ist eine gelieferte Charge gegangen? Heute verteilt sich die Antwort auf solche Fragen auf Bestellungen, Bestätigungen, Lieferscheine, Wareneingänge, Rechnungen und Qualitätsunterlagen. Mit den **Lieferketten-Untersuchungen** liest der Assistent diese Unterlagen zusammen und erklärt die Ursache, mit den Unterlagen, auf die er sich stützt. Diese Seite zeigt, was die fünf Untersuchungsfunktionen beantworten und wie Sie ihre Antworten lesen.

{% hint style="warning" %}
**Dies ist eine Vorschau mit Beispieldaten.** Die fünf Funktionen arbeiten derzeit auf einem **eingebauten Beispieldatensatz**. Sie lesen noch nicht die Bestellungen, Wareneingänge oder Rechnungen Ihrer eigenen Organisation. In einer Organisation ohne den Beispieldatensatz melden die Funktionen, dass sie nichts gefunden haben. Nutzen Sie diese Seite, um zu sehen, was die Funktionen beantworten werden. Treffen Sie damit noch keine Entscheidungen zu Ihren eigenen Rechnungen.

Für Ihre eigenen Rechnungen arbeiten zwei Funktionen bereits mit Ihren DocBits-Daten: [Durchlaufzeiten](invoice-processing-times.md) und [Mengeneinheiten-Abweichungen](uom-reconcile.md). Die [Vertragsprüfung](check-invoice-against-contract.md) arbeitet mit den Dokumenten, die Sie hochladen.
{% endhint %}

{% hint style="info" %}
Die Beispieldaten sind erfunden: fiktive Lieferanten, Bestellungen, Chargen und Beträge. Jede Antwort sagt, dass es synthetische Beispieldaten sind. Die Antworten auf dieser Seite haben wir am 2. Dezember 2026 auf unserer DocBits-Local-Testinstallation gemessen. Die Bildschirmfotos zeigen die englische Oberfläche.
{% endhint %}

## Die fünf Funktionen

| Sie fragen | Die Funktion antwortet mit |
| --- | --- |
| Was wurde zu einer Bestellposition bestellt, bestätigt, versendet, empfangen und berechnet? | Den sechs Mengen nebeneinander, dem Verlauf der Bestelländerungen (Revisionen) und offenen Ausnahmen, etwa einer Bestätigung, die zu einer älteren Bestellrevision gehört. |
| Wo ist die Ware, und warum ist der Wareneingang nicht gebucht? | Dem Zustand (unterwegs, empfangen aber nicht gebucht, gebucht), den getrennt gehaltenen Daten (Versand, Ankunft, Buchung, Rechnung) und der Buchungsverzögerung in Tagen. |
| Warum ist jede überfällige Rechnung nicht bezahlt, und was ist der nächste Schritt? | Der Nummer und dem offenen Betrag, dem Hauptgrund je Rechnung mit den Werten der Belege, einer vorgeschlagenen Rolle und einem nächsten Schritt und den getrennt ausgewiesenen Einsparungen. |
| Woraus setzt sich der Bestand an empfangener, aber noch nicht abgerechneter Ware zusammen? | Jedem Wareneingang mit dem, was gebucht, abgerechnet und übrig ist, dem Alter der offenen Buchungen, Korrekturketten und dem Vergleich mit dem Quellbericht. |
| Wohin ist eine Lieferantencharge gegangen, wie viele Korrekturmaßnahmen-Anforderungen (SCARs) hatte der Lieferant, und wie hoch ist der Verlust? | Der Chargenbilanz (empfangen, je Fertigungslos verbraucht, gesperrt, versendet, ungeklärt), der Zahl der verschiedenen SCARs und dem dokumentierten Verlust mit dem Stand einer Forderung. |

Alle fünf Funktionen **lesen nur**. Sie buchen nichts, zahlen nichts und kontaktieren keinen Lieferanten. Ein nächster Schritt oder eine Forderung ist immer ein **Vorschlag für eine Person**.

## Beispiele mit den Beispieldaten

### Eine Bestellung wurde geändert, die Bestätigung nicht

Eine Bestellung wurde über 1.000 lb Salz angelegt, die Rechnung lautet auf 2.000 lb. Der Assistent zeigt, was auf der Rechnung steht und zu welcher Bestelländerung sie gehört.

<figure><img src="../../.gitbook/assets/ka-scm-po-evidence-en.png" alt="Chat-Antwort: Die Rechnung berechnet 2.000 lb und gehört zu Bestellrevision 2; Revision 1 waren 1.000 lb; die vorliegende Lieferantenbestätigung gehört zu Revision 1, eine Bestätigung für Revision 2 fehlt; die Daten sind synthetische Beispieldatensätze"><figcaption><p>Die Rechnung folgt Revision 2 der Bestellung. Die vorliegende Bestätigung gehört zu Revision 1.</p></figcaption></figure>

Der Assistent hält auseinander, was ein Beleg sagt und was er nicht beweist: Eine Bestelländerung ist **keine** Lieferantenbestätigung, und eine Rechnungsmenge allein beweist nicht, was geliefert wurde.

### Die Ware ist angekommen, der Wareneingang wurde spät gebucht

Dosenbohnen kamen am 1. November an. Die Rechnung kam zuerst und ließ sich keinem gebuchten Wareneingang zuordnen.

<figure><img src="../../.gitbook/assets/ka-scm-receipt-status-en.png" alt="Chat-Antwort zum Wareneingang von Dosenbohnen: physische Ankunft, Buchungsdatum und die Buchungsverzögerung in Tagen, mit den Quelldatensätzen"><figcaption><p>Die Daten von Ankunft und Buchung nebeneinander, mit der Verzögerung in Tagen.</p></figcaption></figure>

Die Buchungsverzögerung ist das Buchungsdatum minus die physische Ankunft, in Kalendertagen. Für Ware, die noch unterwegs ist, gibt es keine Verzögerung.

### Warum sind die Rechnungen überfällig?

<figure><img src="../../.gitbook/assets/ka-scm-overdue-en.png" alt="Chat-Antwort mit 47 überfälligen Rechnungen, gruppiert nach Grund: Wareneingang nicht gebucht, Einheitenumrechnung abgelaufen, Lieferantenbestätigung veraltet, jeweils mit vorgeschlagenem nächsten Schritt und den Einsparungen durch pünktliche Zahlung"><figcaption><p>Jede überfällige Rechnung mit ihrem Grund und nächsten Schritt, gruppiert. Die Einsparungen sind nach Kategorien aufgeführt.</p></figcaption></figure>

* Der offene Betrag überfälliger Rechnungen ist eine **fällig werdende Verbindlichkeit**, nie eine Einsparung.
* Ein Skonto, dessen Frist verstrichen ist, wird als **in der Vergangenheit verpasst** gezeigt. Nur Skonti, die noch offen sind, zählen als verfügbar.
* Vermeidbare Gebühren und Prozesseinsparungen werden nur genannt, wenn sie belegt sind. Sonst sagt der Assistent, dass sie nicht belegt sind.

### Welche Wareneingänge sind nicht abgerechnet, und wie lange schon?

<figure><img src="../../.gitbook/assets/ka-scm-uvr-en.png" alt="Chat-Antwort zu nicht abgerechneten Wareneingängen einer Bestellung: die Wareneingänge, die älter als 30 Tage sind, mit ihrem Alter, dem offenen Betrag und dem, worauf jeder wartet"><figcaption><p>Offene Wareneingänge nach Alter. „Älter als 30 Tage“ heißt: strikt mehr als 30 Tage.</p></figcaption></figure>

Eine Korrektur oder eine neue Buchung hebt die ursprüngliche Buchung nicht auf. Nur eine ausdrückliche Stornierung, die die Buchung nennt, erledigt sie. Ist eine Ursache (Mengeneinheit, geänderte Bestellmenge, späte Buchung) nicht durch einen Beleg gedeckt, nennt der Assistent sie eine Hypothese oder sagt, dass die Ursache fehlt.

### Wohin ist eine verunreinigte Charge gegangen?

<figure><img src="../../.gitbook/assets/ka-scm-lot-scar-en.png" alt="Chat-Antwort zu einer Lieferantencharge: 2.000 lb empfangen, 700 lb und 500 lb in zwei Fertigungslosen verbraucht, 800 lb gesperrt, drei verschiedene SCARs und der dokumentierte Nettoverlust mit dem Hinweis, dass die Forderung ein Entwurf und die Versicherung unbestätigt ist"><figcaption><p>Die Chargenbilanz, die SCARs des Lieferanten und der dokumentierte Verlust. Die Forderung ist ein Entwurf, über den eine Person entscheidet.</p></figcaption></figure>

* Eine Charge wird einem Fertigungslos **nur über dokumentierte Bewegungen** zugeordnet, nie weil Lieferant und Datum zusammenpassen. Eine Menge, die keine Bewegung erklärt, bleibt „ungeklärt“.
* Eine gesperrte Menge ist kein Verlust.
* Mehrere Verlustfälle werden nie zu einer Summe addiert. Versicherung oder Rückgewinnung bleiben „unbestätigt“, bis ein Beleg etwas anderes sagt.

## So fragen Sie

1. Ein Administrator schaltet **Lieferketten-Untersuchungen** ein (siehe unten).
2. Öffnen Sie **Company Brain** → **Chat** und wählen Sie **Smart Reasoning** (angezeigt als **Thorough**). Siehe [Den richtigen Agenten wählen](choose-the-right-agent.md).
3. Fragen Sie mit der Referenz, wie sie gedruckt steht: der Bestellnummer, der Rechnungsnummer, der Wareneingangsnummer oder der Chargennummer.

Beispiele für Fragen:

* „PO-SALT-001 wurde über 1.000 lb Salz angelegt, die Rechnung lautet auf 2.000 lb. Was steht auf der Rechnung, und zu welcher Bestelländerung gehört sie?“
* „Welche Rechnungen sind überfällig, warum, und was ist der nächste Schritt?“
* „Welche Wareneingänge der Bestellung PO-UVR-001 sind älter als 30 Tage, und worauf wartet jeder?“
* „Wohin ist Charge LOT-BEAN-X gegangen, und wie viele SCARs hatte der Lieferant zwischen dem 1. August und dem 28. November?“

## Für Administratoren

Die Funktion ist **standardmäßig aus**. Sie schalten sie pro Organisation ein unter **Einstellungen** → **Module** → **Dokumentenintegration** → Karte **Company Brain** → **Funktionen** → **Lieferketten-Untersuchungen**. Ist der Schalter aus, bietet der Assistent die fünf Funktionen nicht an.

* Die Funktionen lesen nur. Sie buchen nichts.
* Eine Organisation sieht nur ihre eigenen Datensätze, eine Unterorganisation nur ihre eigenen. Eine Referenz, die nicht sichtbar ist, sieht genauso aus wie eine, die nicht existiert.
* Der Schalter verbindet Ihr ERP nicht. Solange keine Verbindung zu Ihren eigenen Datensätzen verfügbar ist, antworten die Funktionen nur aus dem Beispieldatensatz.

## Grenzen

* **Vorschau:** nur Beispieldaten, noch keine Verbindung zu Ihren eigenen Bestellungen, Wareneingängen, Rechnungen oder Qualitätsunterlagen.
* Der Assistent nennt **keine eigenen Schwellenwerte**. Sind Ihre Regeln für das Sperren einer Charge oder für eine späte Buchung nicht hinterlegt, sagt er das.
* Der Wortlaut einer Antwort schwankt von Lauf zu Lauf. Prüfen Sie die Zahlen und die Datensätze, die unter der Antwort genannt sind. Wir haben jede Frage dreimal gestellt. Die Funktionen für Bestelländerungen, nicht abgerechnete Wareneingänge, überfällige Rechnungen und Chargen lieferten in jedem Lauf alle erwarteten Zahlen. Die Wareneingangsfunktion nannte die Buchungsverzögerung in Tagen nur in einem von drei Läufen, als gefragt wurde, warum eine Rechnung nicht passt.

## Verwandte Seiten

* [Rechnungs-Durchlaufzeiten im Chat erklären lassen](invoice-processing-times.md)
* [Mengeneinheiten-Abweichungen im Chat erklären lassen](uom-reconcile.md)
* [Eine Rechnung gegen den Vertrag prüfen](check-invoice-against-contract.md)
