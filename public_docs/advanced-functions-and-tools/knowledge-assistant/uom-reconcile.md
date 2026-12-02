# Mengeneinheiten-Abweichungen im Chat erklären lassen

Stimmen Menge, Einheit oder Preis einer Rechnung nicht mit der Bestellung, dem Wareneingang oder dem Frachtbrief überein, kann Company Brain Ihnen sagen, **warum**. Sie fragen zu einer einzelnen Rechnung. Der Assistent vergleicht Rechnung, Bestellung, Wareneingang und Frachtbrief Zeile für Zeile, rechnet alles auf eine Basiseinheit um und nennt den Umrechnungsfaktor und seine Quelle. Ohne diese Funktion müssten Sie zwei bis drei Stellen selbst prüfen.

{% hint style="info" %}
Diese Funktion ist optional und **standardmäßig aus**. Ein Administrator schaltet sie pro Organisation ein (siehe [Mengeneinheiten-Abgleich einrichten](uom-reconcile-setup.md)). Vergleicht der Assistent die Belege nicht, fragen Sie Ihren Administrator, ob **Mengeneinheiten-Abgleich** eingeschaltet ist.
{% endhint %}

{% hint style="info" %}
Die Beispiele auf dieser Seite verwenden **erfundene Demo-Belege**. Die Werte wurden in den automatisierten Tests der Funktion nachgerechnet. Wie sich die Funktion mit Ihren Belegen und in Ihrer Umgebung verhält, sagt diese Seite nicht.
{% endhint %}

## Was Sie bekommen

Zu einer Rechnung vergleicht der Assistent für jede Rechnungszeile **Menge, Einheit, Preis je Einheit und Summe** über diese Belege:

1. **Rechnung**
2. **Bestellung**
3. **Wareneingang**
4. **Frachtbrief**

Er rechnet jeden Beleg auf eine **Basiseinheit** um und nennt den **Umrechnungsfaktor** mit seiner **Quelle**. Außerdem nennt er die angewendete **Toleranz** und die **Beleg-IDs**, die er als Quellen benutzt hat.

Diese Abweichungstypen kann der Assistent melden:

| Abweichung | Bedeutung |
| --- | --- |
| Einheit | Die Belege verwenden verschiedene Einheiten, zum Beispiel Kisten gegen Stück. |
| Packungsgröße | Dieselbe Einheit enthält eine andere Menge, zum Beispiel eine 40-lb-Kiste in der Bestellung und eine 50-lb-Kiste in der Lieferung. |
| Menge | Die Menge weicht nach der Umrechnung außerhalb der Toleranz ab. |
| Preis je Einheit | Der Preis je Basiseinheit weicht außerhalb der Toleranz ab. Ein anderer Preis je Kiste bei gleichem Preis je Basiseinheit ist **keine** Preisabweichung. |
| Betrag | Die Summe weicht ab, obwohl Menge und Preis je Einheit übereinstimmen. |
| Faktorkonflikt | Der im Artikel hinterlegte Faktor widerspricht der Standardtabelle, zum Beispiel eine UK-Gallone gegen die US-Gallone. Mit diesem Faktor wird nichts verglichen, und der Assistent sagt das. |

Soweit DocBits sie hat, enthält die Antwort außerdem:

* den **Match-Grund**, den DocBits für die Zeile im Bestellabgleich protokolliert hat, oder „nicht protokolliert“, wenn es keinen gibt,
* die **Lieferhistorie** des Lieferanten für den Artikel, damit ein Wechsel der Packungsgröße sichtbar wird.

## So fragen Sie

1. Öffnen Sie **Company Brain** → **Chat**.
2. Wählen Sie unter dem Eingabefeld den Agenten **Smart Reasoning**. Siehe [Den richtigen Agenten wählen](choose-the-right-agent.md).
3. Fragen Sie zu **einer** Rechnung und nennen Sie die **Rechnungsnummer**, den **Dateinamen** oder die **Dokument-ID**.

Beispiele für Fragen:

* „Warum stimmen die Mengen von Rechnung FB-INV-1001B nicht überein?“
* „Warum passt Rechnung FB-INV-1002 nicht zum Wareneingang?“
* „Rechnung FB-INV-1007B ist fehlgeschlagen. Hat der Lieferant die Kartongröße gegenüber früheren Lieferungen geändert?“
* „Warum wurde der Preis auf Rechnung FB-INV-1008 markiert?“

Der Assistent braucht **eine Rechnung**. Passen auf Ihre Angabe mehrere Rechnungen, listet er sie auf und fragt, welche Sie meinen. Eine Frage zu vielen Rechnungen auf einmal beantwortet diese Funktion nicht. Siehe [Grenzen](#grenzen).

## So lesen Sie die Antwort

<figure><img src="../../.gitbook/assets/ka-uom-reconcile-en.png" alt="Chat-Antwort zu einer Rechnung, deren Mengen nicht zur Bestellung passen: eine Tabelle mit Bestellung, Rechnung, Wareneingang und Frachtbrief mit Menge und Basismenge und die Erklärung, dass die Packungsgröße abweicht: 40 lb je Kiste in der Bestellung, 50 lb je Kiste im Frachtbrief"><figcaption><p>Eine echte Antwort: dieselben 4.000 lb, aber eine 40-lb-Kiste in der Bestellung und eine 50-lb-Kiste in der Lieferung. Das Bildschirmfoto zeigt die englische Oberfläche.</p></figcaption></figure>

Eine Antwort besteht jedes Mal aus denselben Bausteinen. Der Wortlaut ist von Fall zu Fall verschieden.

* **Belege je Zeile.** Menge, Einheit, Preis je Einheit und Summe jedes Belegs, mit der Beleg-ID.
* **Basiseinheit und Faktor.** Jede Menge wird in die Basiseinheit umgerechnet gezeigt. Der Assistent nennt den Faktor und seine Quelle (siehe [Woher der Faktor kommt](#woher-der-faktor-kommt)).
* **Abweichungstyp.** Einer oder mehrere der Typen aus der Tabelle oben, oder keine Abweichung.
* **Toleranz.** Der Wert, ob er Prozent oder absolut ist, und woher er stammt.
* **Urteil.** Je Zeile: keine Abweichung, innerhalb der Toleranz (nur die Einheiten unterscheiden sich, oder der Rest ist Rundung), Abweichung oder nicht prüfbar.
* **Quellen.** Die IDs der Belege, die der Assistent benutzt hat.

### Woher der Faktor kommt

| Quelle | Bedeutung |
| --- | --- |
| Artikelstamm | Basiseinheit und Faktor, die für den Artikel in der Bestellzeile hinterlegt sind. |
| Frachtbrief | Aus dem Frachtbrief abgeleitet, zum Beispiel Nettomenge je Stück. Der Assistent kennzeichnet ihn als **abgeleitet**. |
| Wareneingang | Aus dem Wareneingang abgeleitet. Der Assistent kennzeichnet ihn als **abgeleitet**. |
| Standardumrechnung | Eine feste Tabelle für Gewicht (lb, kg, oz, g) und Volumen (gal, l, ml). |

In dieser Reihenfolge vertraut der Assistent den Quellen:

* Für die **Bestellzeile**: Artikelstamm, dann Standardtabelle, dann Lieferung.
* Für **Rechnung, Wareneingang und Frachtbrief**: Frachtbrief, dann Artikelstamm, dann Standardtabelle.

Ein Faktor, der **nur aus dem Wareneingang** abgeleitet wurde, kann genau diesen Wareneingang nicht bestätigen. Der Assistent sagt dann für diesen Vergleich **„nicht prüfbar“** und nennt ihn nicht in Ordnung. Ist gar kein Faktor bekannt, sehen Sie **„Faktor nicht ermittelbar“**. Der Assistent rät nie einen Faktor.

### Toleranz

Der Assistent liest die Toleranzen aus DocBits, so wie es der Bestellabgleich tut:

* **Menge und Einzelpreis:** die Toleranz des Artikels, sonst die Einstellung des Dokumenttyps **INVOICE**. Die Einstellung des Dokumenttyps zählt nur, wenn die Toleranz dort aktiviert ist.
* **Summe:** die Gesamtbetrag-Toleranz des Dokumenttyps INVOICE, sonst die Rundungseinstellungen der Organisation.

Hat Ihre Organisation nichts davon konfiguriert, verwendet der Assistent einen **Standard** von 0,1 Prozent für Menge und Einzelpreis und 2,00 für die Summe und kennzeichnet ihn in der Antwort als **„Standard“**. Die Antwort nennt den Wert, seine Einheit und seine Quelle.

## Beispiele

Die Werte stammen aus erfundenen Demo-Belegen. Alle Beträge sind in USD.

### Beispiel 1: Packungsgröße, 40-lb-Kiste gegen 50-lb-Kiste

Rechnung FB-INV-1001B: 80 Kisten (CS) zu 97,50. Bestellung FB-PO-1001B: 100 CS zu 78,00. Der Artikelstamm sagt 1 CS = 40 lb. Der Lieferant hat 50-lb-Kisten geliefert.

| Beleg | Menge | Preis je Einheit | Summe | Faktor | Basismenge |
| --- | ---: | ---: | ---: | --- | ---: |
| Rechnung FB-INV-1001B | 80 CS | 97,50 | 7.800,00 | 50 lb je CS, Frachtbrief (abgeleitet) | 4.000 lb |
| Bestellung FB-PO-1001B | 100 CS | 78,00 | 7.800,00 | 40 lb je CS, Artikelstamm | 4.000 lb |
| Wareneingang FB-GR-1001B | 4.000 lb | | | Basiseinheit | 4.000 lb |
| Frachtbrief FB-BOL-1001B | 80 Kisten, netto 4.000 lb | | | | 4.000 lb |

* Abweichungstypen: **Einheit** und **Packungsgröße** („40 lb im Artikelstamm, 50 lb laut Frachtbrief“).
* Der Preis je lb beträgt auf Rechnung und Bestellung 1,95. Das ist **keine Preisabweichung**.
* Der Assistent zeigt auch, was der Faktor aus dem Artikelstamm ergäbe: 80 x 40 lb = 3.200 lb.
* Urteil: **Abweichung** (Packungsgröße).

### Beispiel 2: Kisten gegen Stück, Faktor nur aus dem Wareneingang

Rechnung FB-INV-1002: 50 CS zu 42,00, Summe 2.100,00. Der Wareneingang FB-GR-1002 bucht 300 Stück (EA). Der Frachtbrief nennt 50 Kisten. Im Artikelstamm ist kein Faktor hinterlegt.

* Der Assistent leitet aus der Lieferung 1 CS = 6 EA ab und kennzeichnet das als **abgeleitet**: 50 CS = 300 EA, 42,00 je CS = 7,00 je EA.
* Abweichungstyp: **Einheit**.
* Weil der Faktor nur aus dem Wareneingang stammt, kann er den Wareneingang nicht bestätigen. Das Urteil lautet **nicht prüfbar**.
* Ein Administrator kann Basiseinheit und Faktor im Artikelstamm pflegen, damit der Faktor nicht aus der Lieferung abgeleitet werden muss. Siehe [Mengeneinheiten-Abgleich einrichten](uom-reconcile-setup.md).

### Beispiel 3: Kilogramm gegen Pfund, Rundung

Rechnung FB-INV-1003: 1.200 kg zu 5,80, Summe 6.960,00. Bestellung FB-PO-1003: 2.646 lb zu 2,63, Summe 6.958,98. Wareneingang FB-GR-1003: 2.645 lb.

* Quelle des Faktors: **Standardumrechnung** (nicht abgeleitet). 1.200 kg = 2.645,55 lb.
* Preis je lb: 2,63 auf der Rechnung (5,80 je kg) und 2,63 auf der Bestellung.
* Die Summe weicht um 1,02 ab. Mit der Standardtoleranz von 2,00 liegt das innerhalb der Toleranz.
* Abweichungstyp: **Einheit**. Urteil: **innerhalb der Toleranz**. Auch die Mengenvergleiche liegen alle innerhalb der Toleranz.

### Beispiel 4: Der Lieferant hat die Packungsgröße geändert

Rechnung FB-INV-1007B: 120 Kartons (CTN) zu 60,00. Bestellung: 100 CTN zu 72,00, Artikelstamm 1 CTN = 30 lb. Wareneingang FB-GR-1007B: 3.000 lb. Eine frühere Lieferung desselben Lieferanten, FB-GR-1007A, hatte 30-lb-Kartons.

* Der Preis je lb beträgt auf Rechnung und Bestellung 2,40.
* Abweichungstypen: **Einheit** und **Packungsgröße**.
* Aus der Lieferhistorie ergänzt der Assistent: „Vorlieferung FB-GR-1007A: 1 CTN = 30 lb, jetzt 25 lb“.
* Urteil: **Abweichung** (Packungsgröße). Gewicht und Preis je lb sind gleich; nur die Kartongröße hat sich geändert.

## Was „nicht protokolliert“ und „nicht prüfbar“ heißen

* **nicht protokolliert:** DocBits hat für diese Zeile keinen Eintrag zum Grund im Bestellabgleich. Der Assistent rät keinen Grund.
* **nicht prüfbar:** Ein Beleg ließ sich nicht umrechnen oder vergleichen, zum Beispiel weil der Faktor nur aus demselben Wareneingang stammt, die Währung abweicht oder ein Faktor fehlt. Es heißt **nicht**, dass die Zeile in Ordnung ist.

## Warum „keine Rechnung gefunden“ erscheint

Sie sehen nur Rechnungen **Ihrer eigenen Sicht**. Arbeitet Ihr Benutzer in einer Sub-Organisation, werden Rechnungen anderer Sub-Organisationen **nicht gefunden**. Der Assistent antwortet dann, dass er keine Rechnung gefunden hat, und sagt nicht, ob die Rechnung anderswo existiert. Erwarten Sie, dass die Rechnung existiert, prüfen Sie die Rechnungsnummer und fragen Sie Ihren Administrator, in welcher Organisation Sie arbeiten.

## Grenzen

* **Lesen, nicht ändern.** Der Assistent erklärt. Er ändert keine Umrechnungsfaktoren, Einheiten oder Belege. Ein Vorschlag zur Korrektur gehört nicht zu dieser Funktion.
* **Eine Rechnung pro Frage.** Die Funktion arbeitet für Rechnungen. Für andere Dokumenttypen findet sie keinen Ausgangspunkt.
* **Höchstens 50 Rechnungszeilen und 5 Bestellungen pro Frage.** Hat eine Rechnung mehr, sagt die Antwort das („gaps“) und vergleicht nur die ersten.
* **Teillieferungen, Teilrechnungen und Gutschriften werden nicht als Abweichung bewertet.** Eine Menge unter der Bestellung oder der Lieferung wird nicht als Abweichung gemeldet. Zeilen mit negativer Menge oder negativem Betrag (Gutschrift, Storno) werden nicht verglichen.
* **Währung.** Die Währung der Rechnung wird mit der der Bestellung verglichen. Weicht sie ab oder ist sie unbekannt, sind Preis und Summe **nicht vergleichbar**.
* **Keine geratenen Zahlen.** Eine Zahl, die man auf zwei Arten lesen kann, etwa „12,500“, wird nicht verglichen.
* **Die Daten müssen in DocBits vorliegen.** Bestellung, Wareneingang und Frachtbrief müssen in DocBits verfügbar sein, zum Beispiel über die ERP-Synchronisation. Fehlt ein Beleg, zeigt die Antwort eine Lücke.

## Meldungen, die Sie sehen können

| Meldung | Bedeutung | Was Sie tun können |
| --- | --- | --- |
| keine Rechnung gefunden | In Ihrer Sicht gibt es keine Rechnung mit dieser Nummer, diesem Dateinamen oder dieser ID, oder sie gehört zu einer anderen Sub-Organisation. | Prüfen Sie Nummer oder ID. Fragen Sie Ihren Administrator, in welcher Organisation Sie arbeiten. |
| mehrere Rechnungen passen | Auf Ihre Angabe passt mehr als eine Rechnung. | Sagen Sie, welche Sie meinen, zum Beispiel mit der Dokument-ID. |
| Faktor nicht ermittelbar | Für eine Einheit ist kein Umrechnungsfaktor bekannt. | Bitten Sie Ihren Administrator, Basiseinheit und Faktor im Artikelstamm zu pflegen. |
| nicht prüfbar | Der Vergleich lässt sich nicht verlässlich durchführen. | Lesen Sie den Grund in der Antwort, zum Beispiel „Faktor aus demselben Wareneingang abgeleitet“. |
| nicht protokolliert | DocBits hat für diese Zeile keinen protokollierten Match-Grund. | Nichts nötig. |
| Standard (Toleranz) | Es wurde keine Toleranz Ihrer Organisation gefunden; es gelten die Standardwerte. | Fragen Sie Ihren Administrator, ob eine Toleranz konfiguriert werden soll. |

Siehe auch: [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md), [Den richtigen Agenten wählen](choose-the-right-agent.md), [Rechnungs-Durchlaufzeiten im Chat erklären lassen](invoice-processing-times.md) und [Was Company Brain kann und was nicht](what-it-can-and-cannot-do.md).
