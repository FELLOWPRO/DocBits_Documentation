# Rechnungs-Durchlaufzeiten im Chat erklären lassen

Wurde eine Rechnung zu spät bezahlt, kann Company Brain Ihnen sagen, **wo die Zeit geblieben ist**. Sie fragen zu einer einzelnen Rechnung, und der Assistent erklärt die Durchlaufzeit Schritt für Schritt, mit Tagen je Schritt. Er berechnet die Antwort aus dem Dokument-Verlauf, den Rechnungsdaten und dem Importzeitpunkt.

{% hint style="info" %}
Diese Funktion ist optional und **standardmäßig aus**. Ein Administrator schaltet sie pro Organisation ein (siehe [Rechnungs-Durchlaufzeiten einrichten](invoice-processing-times-setup.md)). Liefert der Assistent Ihnen keinen Ablauf, fragen Sie Ihren Administrator, ob **Rechnungs-Durchlaufzeiten** eingeschaltet ist.
{% endhint %}

{% hint style="info" %}
Die Beispiele auf dieser Seite verwenden **erfundene Demo-Rechnungen**. Das hier beschriebene Verhalten haben wir am 28. November 2026 auf unserer DocBits-Local-Testinstallation gemessen. Wie sich die Funktion mit Ihren Rechnungen und in Ihrer Umgebung verhält, sagt diese Seite nicht.
{% endhint %}

## Was Sie bekommen

Zu einer Rechnung erklärt der Assistent die Durchlaufzeit in diesen Schritten, jeweils mit der Zahl der Tage:

1. **Eingang**: die Quelle und der Zeitstempel, zu dem die Rechnung eingetroffen ist.
2. **Anlage im System**
3. **Extraktion**
4. **Validierung**
5. **Freigabe**
6. **Export**
7. **Zahlung**

Enthält ein Vertrag eine Zahlungsfrist (zum Beispiel in einem Rahmenvertrag), vergleicht der Assistent sie mit der Fälligkeit aus Ihrem ERP und benennt einen Widerspruch, falls es einen gibt. Siehe [Vertragsangaben](#vertragsangaben).

## So fragen Sie

1. Öffnen Sie **Company Brain** → **Chat**.
2. Wählen Sie unter dem Eingabefeld den Agenten **Smart Reasoning**. Siehe [Den richtigen Agenten wählen](choose-the-right-agent.md).
3. Fragen Sie zu **einer** Rechnung und nennen Sie die **Rechnungsnummer** oder die **Dokument-ID**.

Beispiele für Fragen:

* „Warum wurde Rechnung DEMO-UC1-R09 zu spät bezahlt?“
* „Wo ist bei Rechnung DEMO-UC1-R09 die Zeit geblieben?“
* „Wie viele Tage hat die Freigabe von Rechnung DEMO-UC1-R09 gedauert?“
* „Wurde bei Rechnung DEMO-UC1-R09 die Skontofrist verpasst?“

Der Assistent braucht **eine Rechnung**. Eine Frage zu vielen Rechnungen auf einmal („Welche Rechnungen wurden diesen Monat zu spät bezahlt?“) beantwortet diese Funktion nicht. Siehe [Grenzen](#grenzen).

## Beispielantwort

Die Werte stammen aus der erfundenen Demo-Rechnung DEMO-UC1-R09. Der Wortlaut einer Antwort ist von Fall zu Fall verschieden; verlassen können Sie sich darauf, dass jeder Schritt seine Tage trägt.

> **Rechnung DEMO-UC1-R09 wurde 6 Tage zu spät bezahlt.**
>
> * Vom Eingang bis zur Zahlung: **20 Tage** insgesamt, bei einer Zahlungsfrist von 14 Tagen netto.
> * Eingang: 10 Tage.
> * Freigabe: 9 Tage.
> * Zahlung: 1 Tag.

<figure><img src="../../.gitbook/assets/ka-invoice-timeline-en.png" alt="Chat-Antwort zu einer Rechnung: eine Tabelle mit den Tagen je Schritt vom Rechnungsdatum bis zur Zahlung, die Rechnung 6 Tage zu spät bezahlt, und der Hinweis, dass die längsten Schritte Hinweise und kein Beweis der Ursache sind"><figcaption><p>Die Tage je Schritt in einer echten Antwort auf die Frage „Wo sind die Tage geblieben? Warum wurde diese Rechnung zu spät bezahlt?“ Das Bildschirmfoto zeigt die englische Oberfläche.</p></figcaption></figure>

So lesen Sie die Antwort: Am längsten dauerten die ersten 10 Tage und die 9 Tage der Freigabe. Diese beiden Schritte erklären den größten Teil der Verspätung. Öffnen Sie die Rechnung in DocBits, um den Verlauf hinter jedem Schritt zu sehen.

## Vertragsangaben

Angaben aus einem Vertrag, zum Beispiel die Zahlungsfrist eines Rahmenvertrags, **liest der Assistent aus den Verträgen in einer Wissensdatenbank**. Sie sind nicht als strukturierte Felder hinterlegt.

* Widersprechen sich Vertrag und ERP-Fälligkeit, nennt der Assistent beide Werte.
* Bei einer Rechnung **ohne Vertrag** sehen Sie „kein strukturierter Vertrag“. Der Assistent arbeitet dann nur mit den Daten der Rechnung.

## Was „nicht erfasst“ heißt

Manche Schritte werden nicht bei jeder Rechnung im System erfasst, zum Beispiel Freigabe, Export oder Zahlung. Der Assistent rät für einen solchen Schritt keinen Wert. Er schreibt **„nicht erfasst“**. Das heißt: DocBits hat für diesen Schritt keinen Zeitstempel, nicht dass der Schritt keine Zeit gebraucht hat.

## Warum „keine Rechnung gefunden“ erscheint

Sie sehen nur Rechnungen **Ihrer eigenen Sicht**. Arbeitet Ihr Benutzer in einer Sub-Organisation, werden Rechnungen anderer Sub-Organisationen **nicht gefunden**. Der Assistent antwortet dann „keine Rechnung gefunden“ und sagt nicht, ob die Rechnung anderswo existiert. Erwarten Sie, dass die Rechnung existiert, prüfen Sie die Rechnungsnummer und fragen Sie Ihren Administrator, in welcher Organisation Sie arbeiten.

## Grenzen

* **Keine Beträge.** Der Assistent erklärt Zeiten, keine Summen. Es fehlt zum Beispiel der Betrag eines Skontos. Eine verpasste Skontofrist lässt sich nur über die Tage erkennen.
* **Eine Rechnung pro Frage.** Eine Auswertung über viele Rechnungen (zum Beispiel die durchschnittliche Durchlaufzeit je Lieferant) gibt es noch nicht. Sie ist geplant, aber nicht vorhanden.
* **Der Freigeber als Person wird nicht ausgewertet.** Sie sehen, wie lange die Freigabe gedauert hat, nicht, wer freigegeben hat.
* **Kalendertage.** Alle Tage sind Kalendertage, auch Wochenenden und Feiertage.
* **Gerundete Werte.** Der Assistent rundet. Zum Beispiel werden 8,83 Tage Freigabe als 9 Tage genannt.

## Meldungen, die Sie sehen können

| Meldung | Bedeutung | Was Sie tun können |
| --- | --- | --- |
| keine Rechnung gefunden | In Ihrer Sicht gibt es keine Rechnung mit dieser Nummer oder ID, oder sie gehört zu einer anderen Sub-Organisation. | Prüfen Sie Nummer oder ID. Fragen Sie Ihren Administrator, in welcher Organisation Sie arbeiten. |
| nicht erfasst (bei einem Schritt) | DocBits hat für diesen Schritt keinen Zeitstempel. | Öffnen Sie die Rechnung und prüfen Sie ihren Verlauf. |
| kein strukturierter Vertrag | Für diese Rechnung liegt keine Vertragsangabe vor. | Nichts nötig; der Assistent arbeitet nur mit den Rechnungsdaten. |

Siehe auch: [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md), [Den richtigen Agenten wählen](choose-the-right-agent.md) und [Was Company Brain kann und was nicht](what-it-can-and-cannot-do.md).
