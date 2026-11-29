# Einkauf, Wareneingang, Kreditoren und Lieferantenqualität im Chat untersuchen

Mit den **Lieferketten-Untersuchungen** kann der Wissensassistent fünf Arten von Fragen aus den Belegen beantworten: was eine Bestellzeile aussagt, wo die Ware wirklich ist, woraus sich der Saldo der Wareneingänge ohne Rechnung (UVR) zusammensetzt, warum Rechnungen überfällig sind und wohin eine Lieferantencharge gegangen ist. Der Assistent liest die Belege, übernimmt Zahlen und Daten genau so, wie DocBits sie hat, und nennt die Quellen. Er bucht nicht, zahlt nicht und kontaktiert niemanden.

{% hint style="info" %}
Diese Funktion ist optional und **standardmäßig aus**. Ein Administrator schaltet sie pro Organisation ein (siehe [Lieferketten-Untersuchungen einrichten](supply-chain-investigations-setup.md)). Beantwortet der Assistent diese Fragen nicht aus Belegen, fragen Sie Ihren Administrator.
{% endhint %}

{% hint style="warning" %}
**Bitte zuerst lesen: Die Daten hinter dieser Stufe sind synthetisch.** In dieser Stufe lesen die fünf Untersuchungen nur einen **erfundenen Demo-Datensatz** (Marker `DEMO-SCM`). Es gibt **keine Live-Anbindung** an Infor ERP / SAP oder ein anderes ERP. Die Zahlen auf dieser Seite stammen aus diesem Demo-Datensatz und wurden von einem Prüfskript nachgerechnet. Sie sind keine Auswertung Ihrer Belege. Wie sich die Untersuchungen mit Ihren eigenen Daten verhalten, sagt diese Seite nicht. Beruht eine Antwort auf Demo-Daten, ist der Assistent angewiesen, das zu sagen.
{% endhint %}

## Die fünf Untersuchungen

Jede Untersuchung beantwortet eine Art von Frage. Sie wählen kein Werkzeug aus. Sie fragen in Ihren eigenen Worten, und der Assistent nimmt die passende Untersuchung.

| Untersuchung | Die Frage, die sie beantwortet |
| --- | --- |
| **Bestellnachweis** (`po_evidence`) | Was wurde zu einer Bestellzeile bestellt, bestätigt, versandt, empfangen und berechnet, und welcher Beleg stützt welche Menge? |
| **Wareneingangsstatus** (`receipt_status`) | Wo ist die Ware wirklich, was ist darüber gebucht, und wie spät ist die Buchung? |
| **UVR-Abgleich** (`uvr_reconcile`) | Woraus besteht der UVR-Saldo, welche Wareneingänge sind offen und wie viel ist älter als eine Anzahl Tage? |
| **Überfällige Rechnungen** (`overdue_invoices`) | Warum ist jede überfällige Rechnung nicht bezahlt, und was braucht sie als Nächstes? |
| **Qualitätsfall** (`quality_case`) | Wohin ging eine Lieferantencharge, wie viele SCARs hat ein Lieferant und was hat das Problem gekostet? |

## So fragen Sie

1. Öffnen Sie **Wissensassistent** → **Chat**.
2. Stellen Sie Ihre Frage. Nennen Sie die Referenz so, wie sie auf dem Beleg steht: Bestellnummer, Rechnungsnummer, Wareneingangs-ID, Chargennummer oder Lieferanten-ID.
3. Nennen Sie ein Datum nur, wenn Sie die Lage an einem bestimmten Tag wissen wollen. Ohne Datum nimmt der Assistent das Datum der Daten. Im Demo-Datensatz ist das der **28. November 2026**. Der Assistent nimmt das Datum nie von der Systemuhr.

## Beispiel 1: Was die Belege zu einer Bestellzeile sagen

Frage: „Was sagen die Belege zu Bestellung PO-SALT-001, Zeile 1?“

In den Demodaten waren **1.000 lb** in Revision 1 bestellt, in Revision 2 wurde auf **2.000 lb** erhöht. Die Lieferantenbestätigung bezieht sich noch auf Revision 1. Die Rechnung lautet auf 2.000 lb zu 0,50 USD, das sind 1.000,00 USD.

* Der Assistent zeigt die sechs Mengen getrennt: bestellt, bestätigt, versandt, physisch empfangen, als Wareneingang gebucht und berechnet, jeweils in der Originaleinheit.
* Er nennt die offene Ausnahme: eine **veraltete Bestätigung**. Die Bestätigung deckt 1.000 lb von Revision 1, nicht die 2.000 lb von Revision 2.
* Eine Änderung der Bestellung ist keine Bestätigung des Lieferanten. Fehlt die Bestätigung oder ist sie veraltet, sagt der Assistent das.
* In einer Variante der Demodaten gibt es eine gültige Bestätigung von Revision 2 über 2.000 lb. Dann erscheint die Ausnahme nicht.

## Beispiel 2: Wo die Ware ist

Frage: „Ist die Bestellung PO-CANS-001 angekommen, und warum ist der Wareneingang nicht gebucht?“

In den Demodaten sind die Dosenbohnen am **1. November** physisch eingetroffen. Die Rechnung trägt das Datum 2. November, der Wareneingang wurde am 3. November erfasst und am **22. November** gebucht.

* Zum 10. November waren die Waren empfangen, aber nicht gebucht, und die Buchung war seit **9 Tagen** offen. Der Abgleich darf auf der Wareneingangsseite weiterlaufen.
* Zum 23. November ist der Wareneingang gebucht. Der Buchungsverzug beträgt **21 Kalendertage**.
* Die Pfefferbestellung (PO-PEP-001) ist anders. Die Ware ist **noch unterwegs**, obwohl eine Rechnung vorliegt. Das ist **kein** Buchungsverzug. Eine Rechnung beweist nicht, dass die Ware angekommen ist.

Der Assistent nennt die Tage genau so, wie DocBits sie berechnet. Er nennt einen Verzug nicht zu lang oder zu kurz, weil keine Schwelle hinterlegt ist.

## Beispiel 3: UVR, Wareneingang ohne Rechnung

Frage: „Woraus besteht die UVR zu PO-UVR-001, und wie viel ist älter als 30 Tage?“

In den Demodaten sind die offenen Buchungen 31, 30 und 29 Tage alt mit 500, 400 und 300 USD. **Älter als 30 Tage heißt strikt mehr als 30 Tage.** Nur die Buchung über 500 USD zählt. Die Buchung, die genau 30 Tage alt ist, zählt nicht.

* **Variante A** (mit Storno): netto 1.000 USD, UVR 0 USD.
* **Variante B** (ohne Storno): netto 3.500 USD, UVR 2.500 USD.
* Das Alter zählt ab dem Buchungsdatum.
* Nur ein ausdrücklicher Storno, der die stornierte Buchung nennt, gleicht diese Buchung aus. Eine neue Buchung hebt das Original nie auf.
* Der Assistent vergleicht den berechneten Saldo mit dem Quellbericht (Abstimmung). Ist die Differenz nicht null oder nicht erklärt, sagt er das.
* In den Demodaten nennt kein Beleg eine Ursache für die offenen Positionen. Der Assistent sagt dann, dass die Ursache **fehlt**. Er rät keine.

## Beispiel 4: Warum Rechnungen überfällig sind

Frage: „Warum sind unsere Rechnungen überfällig, und wie viele?“

In den Demodaten gibt es **47 überfällige Rechnungen** mit **47.000 USD** offen. Der Assistent nennt für jede Rechnung einen primären Blocker:

| Primärer Blocker | Rechnungen |
| --- | ---: |
| Wareneingang nicht gebucht | 20 |
| Mengeneinheit ungeklärt | 15 |
| Bestätigung veraltet | 12 |

* Treffen mehrere Blocker zu, ist der erste zutreffende in dieser Reihenfolge der primäre: Wareneingang nicht gebucht, Mengeneinheit, veraltete Bestätigung. Diese Reihenfolge ist eine Annahme des Demo-Datensatzes. Sie ist als solche markiert.
* **Skonto.** Bei 2 Prozent wurden in der Vergangenheit **940 USD** Skonto verpasst. Sie lassen sich durch eine Zahlung jetzt nicht mehr erreichen. **0 USD** sind heute noch erreichbar.
* Der offene Betrag von 47.000 USD ist **keine Einsparung**. Er ist eine Verbindlichkeit, die fällig wird. Vermeidbare Gebühren und modellierte Prozesseinsparungen sind in den Daten **nicht belegt**, und der Assistent sagt das.
* Fragen Sie zu einer einzelnen Rechnung, zum Beispiel INV-OVA-001, erhalten Sie deren Belege und den konkreten Grund.
* Eine lange Liste wird seitenweise gezeigt, standardmäßig 25 Rechnungen pro Seite. Die Summen decken immer alle überfälligen Rechnungen ab. Der Assistent sagt, wenn eine Liste unvollständig ist.
* Zu den Demodaten wurde keine Kunden-Heatmap geliefert. Der Assistent sagt das und zeichnet keine aus Vermutungen.

## Beispiel 5: Lieferantencharge und SCARs

Frage: „Wohin ging die Charge LOT-BEAN-X, und wie viele SCARs hat der Lieferant?“

In den Demodaten umfasst der Wareneingang (abc123) **2.000 lb**. Er teilt sich in **700 lb** (Charge A), **500 lb** (Charge B) und **800 lb** gesperrt. Der Rest beträgt **0 lb**.

* Eine Charge wird nur über belegte Bewegungen verknüpft. Ein gleicher Lieferant oder ein gleiches Datum reicht nicht. Menge, die keine Bewegung erklärt, bleibt **ungeklärt**.
* **3 SCARs** des Lieferanten im Zeitraum: 2 offen und 1 geschlossen. Ein Duplikat wurde entfernt. Ein SCAR eines anderen Lieferanten wurde ausgeschlossen.
* **Verlust:** brutto 11.000 USD, Gutschriften -1.500 USD, **netto 9.500 USD**. Der Nettoverlust ist die belegte Zahl für einen Anspruchsentwurf. Eine alternative Bewertung steht daneben und wird nie addiert. Eine gesperrte Menge ist kein Verlust.
* **Versicherung oder Erstattung bleibt unbestätigt.** Der Assistent sagt nicht, dass ein Anspruch bezahlt wird.
* Die Charge sperren, den Lieferanten kontaktieren und einen Anspruch einreichen erscheinen nur als **Entwürfe**, über die eine Person entscheidet. Nichts wurde ausgeführt.
* Der Assistent zitiert eine hinterlegte Sperrregel. Ist keine hinterlegt, sagt er „keine Regel hinterlegt“. Er erfindet keine Schwelle, zum Beispiel eine Anzahl Beanstandungen, ab der gesperrt wird.

## So lesen Sie die Antwort

Jede Feststellung in einer Antwort hat einen von vier Zuständen. Der Assistent gibt den Zustand unverändert weiter.

| Zustand | Bedeutung |
| --- | --- |
| **belegt** (verified) | Ein Beleg oder mehrere übereinstimmende Belege sagen es. |
| **widersprüchlich** (contradictory) | Belege sagen Verschiedenes. Der Assistent nennt beide. |
| **fehlend** (missing) | Der Beleg oder das Ereignis, das es klären würde, existiert nicht. Der Assistent nennt, was fehlt. Er schätzt nicht. |
| **Hypothese** (hypothesis) | Es gibt nur einen indirekten Hinweis. Der Assistent kennzeichnet ihn als Hypothese, nicht belegt. Sie wird nie zur Tatsache. |

* **Quellen.** Zu jeder Aussage gehören die IDs der Belege dahinter. Eine Aussage ohne Quelle ist in einer Antwort nicht zulässig.
* **Zahlen.** Der Assistent zitiert Zahlen, Daten, Tage und Beträge der Untersuchung mit Einheit und Währung. Er rechnet, rundet oder wandelt sie nicht selbst um.
* **Lücken.** Fehlt etwas, nennt die Antwort es als Lücke.
* **Vorschläge.** Eine zuständige Rolle und ein nächster Schritt sind **Vorschläge**, keine Entscheidungen. Sie stammen aus einer festen Liste: Einkauf, Wareneingang, Kreditorenbuchhaltung, Lieferantenqualität, Stammdaten.

## Was der Assistent sagt, wenn er nichts findet

* **Nichts gefunden.** Gibt es zu Ihrer Referenz nichts, was Sie sehen dürfen, sagt der Assistent nur, dass er nichts gefunden hat. Er nennt keinen Grund und keinen Hinweis, ob der Datensatz anderswo existiert.
* **Mehrere Treffer.** Passen mehrere Datensätze, listet der Assistent sie auf und fragt, welchen Sie meinen. Bei einer Bestellung mit mehreren Zeilen brauchen Sie die Zeilennummer.

## Grenzen

* **Nur lesend.** Die Untersuchungen buchen nicht, zahlen nicht, kontaktieren keinen Lieferanten, ändern keinen Beleg und reichen keinen Versicherungsanspruch ein.
* **Versicherung bleibt unbestätigt.** Ein Anspruchsstatus gilt nur dann als bestätigt, wenn die Daten eine Deckungsreferenz nennen. Die Demodaten tun das nicht.
* **Keine erfundenen Schwellen.** Der Assistent sagt nicht, dass ein Verzug zu lang ist oder wann eine Charge gesperrt werden muss, es sei denn, eine hinterlegte Regel sagt es.
* **In dieser Stufe nur Demodaten.** Die Untersuchungen nutzen einen festen, erfundenen Datensatz. Sie lesen **nicht** live aus Infor ERP / SAP oder einem anderen ERP. Verwenden Sie eine Antwort nicht als Auswertung Ihres eigenen Geschäfts.
* **Keine Zusicherung.** Die Werte auf dieser Seite wurden für die Demodaten nachgerechnet. Diese Seite sagt nichts darüber, wie vollständig oder richtig Antworten für Ihre Daten sind.
* **Begrenzung der Anfragen.** Pro Organisation und Serverinstanz werden höchstens 30 Fragen pro Minute beantwortet. Weitere Anfragen müssen warten.

Siehe auch: [Lieferketten-Untersuchungen einrichten](supply-chain-investigations-setup.md), [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md), [Den richtigen Agenten wählen](choose-the-right-agent.md) und [Was er kann und was nicht](what-it-can-and-cannot-do.md).
