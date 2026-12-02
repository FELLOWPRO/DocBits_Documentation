# Eine Rechnung gegen den Vertrag prüfen

Eine Rechnung kann in Kleinigkeiten falsch sein: eine Rabattstufe, die nicht angewendet wurde, ein Skonto, das niedriger ist als vereinbart, eine Menge, die höher ist als geliefert. Das von Hand zu prüfen heißt, Rechnung, Vertrag und Lieferschein nebeneinander zu lesen. In **Company Brain** lassen Sie den Assistenten den Vergleich machen. Sie erhalten eine Tabelle mit dem Wert auf der Rechnung, dem Wert im Vertrag oder Lieferschein, der Abweichung und der Stelle, an der jeder Wert steht.

{% hint style="info" %}
Die Beispiele auf dieser Seite verwenden einen **erfundenen Demo-Satz**: einen Rahmenvertrag, eine Rechnung und einen Lieferschein (ein Scan) eines fiktiven Lieferanten. Die Rechnung enthält absichtlich drei Abweichungen. Das hier beschriebene Verhalten haben wir am 2. Dezember 2026 auf unserer DocBits-Local-Testinstallation gemessen. Wie sich der Assistent mit Ihren Dokumenten verhält, sagt diese Seite nicht. Siehe [Was Company Brain kann und was nicht](what-it-can-and-cannot-do.md).
{% endhint %}

## Was Sie bekommen

Der Assistent vergleicht die Rechnung mit dem **Rahmenvertrag** und dem **Lieferschein** und meldet zu jedem Prüfpunkt:

| Prüfpunkt | Verglichen mit |
| --- | --- |
| Menge je Position | Lieferschein (der Vertrag kann festlegen, dass die gelieferte Menge berechnet wird) |
| Einzelpreis je Position | Preisliste des Vertrags, wenn sie in Ihren Dokumenten liegt |
| Mengenrabatt (Stufe) | Rabattstufen des Vertrags, berechnet aus der Zwischensumme der Rechnung |
| Skonto und Zahlungsfrist | Zahlungsklausel des Vertrags |
| Jahresbonus | Bonusstufen des Vertrags, wenn der Jahresumsatz bekannt ist |
| Offene Reklamationen zur selben Lieferung | Reklamationsliste, wenn sie in Ihren Dokumenten liegt |

Zu jeder Abweichung **rechnet der Assistent offen vor**, zum Beispiel „50 Stück × 3,20 Euro = 160,00 Euro“. Punkte, die übereinstimmen, sind als solche gekennzeichnet. Punkte, die er nicht prüfen kann, nennt er mit dem Grund („Preisliste liegt nicht in den Dokumenten“).

In unserem Demo-Lauf fand der Assistent alle drei Abweichungen der Rechnung:

| Abweichung auf der Demo-Rechnung | Was der Assistent gemeldet hat |
| --- | --- |
| Rabatt 2 % statt 4 % | Die Zwischensumme von 17.115,00 Euro liegt über der Stufe von 15.000 Euro in § 3, also gelten 4 %: Der Rabatt ist zu niedrig (342,30 Euro auf der Rechnung gegenüber 684,60 Euro auf die Zwischensumme). |
| Skonto 1 % statt 2 % | Die Zahlungsklausel (§ 5) gewährt 2 % innerhalb von 14 Tagen. |
| 800 Stück berechnet, 750 geliefert | Der Lieferschein weist 750 gelieferte Stück aus. § 6 sagt, dass die gelieferte Menge berechnet wird. Differenz 50 Stück, 160,00 Euro. |

Die Zahlungsfrist (30 Tage netto) stimmt mit dem Vertrag überein, und der Assistent hat sie **nicht** als Abweichung gemeldet.

<figure><img src="../../.gitbook/assets/ka-invoice-check-1-en.png" alt="Chat mit dem Assistenten Konditionen-Prüfer: die Frage, eine Rechnung gegen Rahmenvertrag und Lieferschein zu prüfen, und die ersten Zeilen der Ergebnistabelle mit den Mengenprüfungen und den 50 zu viel berechneten Stück"><figcaption><p>Die Frage und die ersten Zeilen: Mengen gegen den Lieferschein, die 50 Stück zu viel bei Position 4. Die Bildschirmfotos zeigen die englische Oberfläche.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-invoice-check-2-en.png" alt="Rest der Ergebnistabelle: Stufenrabatt zwei statt vier Prozent, Zahlungsfrist stimmt, Skonto ein statt zwei Prozent, Jahresbonus nicht bestimmbar, offene Reklamation und der Hinweis, dass die Preisliste nicht in den Dokumenten liegt"><figcaption><p>Rabatt, Skonto und Zahlungsfrist. Jede Zeile nennt die Dokumente, aus denen sie stammt.</p></figcaption></figure>

## Was Sie zuerst brauchen

1. **Die Dokumente liegen in einer Wissensdatenbank:** der Rahmenvertrag, die Rechnung und der Lieferschein, dazu die Preisliste und die Reklamationsliste, wenn Sie sie haben. Laden Sie sie in eine Wissensdatenbank hoch oder nutzen Sie die Wissensdatenbanken der Branchenvorlage.
2. **Der Assistent.** Am einfachsten starten Sie mit der [Branchenvorlage für Handel](industry-templates/trade.md). Ein Administrator schaltet sie ein, und Sie erhalten den Assistenten **Konditionen-Prüfer** mit seinen Wissensdatenbanken. Ohne die Vorlage wählen Sie **Smart Reasoning** (angezeigt als **Thorough**) und wählen die Wissensdatenbank mit **@**.

{% hint style="info" %}
Die Namen der Wissensdatenbanken und Assistenten der Vorlage kommen mit der Vorlage und sind derzeit auf Deutsch.
{% endhint %}

## So fragen Sie

1. Öffnen Sie **Company Brain** → **Chat**.
2. Wählen Sie den Assistenten **Konditionen-Prüfer** oder **Smart Reasoning** mit Ihrer Wissensdatenbank.
3. Nennen Sie die Rechnung mit ihrer Nummer und den Lieferanten und bitten Sie um jede Abweichung mit ihrer Quelle. Zum Beispiel:

> Prüfe die Rechnung RE-2026-11-0457 von Nordwerk Stahlhandel gegen den Rahmenvertrag und den Lieferschein. Nenne jede Abweichung mit dem Wert auf der Rechnung, dem Wert im Vertrag oder Lieferschein und der Stelle, an der er steht.

Die Antwort folgt der Sprache Ihrer Frage, auch wenn die Dokumente in einer anderen Sprache vorliegen.

## Wenn der Assistent Ihnen eine Frage stellt

Fehlt ein Wert, kann der Assistent Sie danach fragen. Über dem Eingabefeld erscheint eine Karte **Question for you** mit einem Countdown von etwa zwei Minuten. In unserem Demo-Satz lagen die Preisliste und der Jahresumsatz nicht in den Dokumenten, deshalb fragte der Assistent danach.

<figure><img src="../../.gitbook/assets/ka-invoice-check-question-en.png" alt="Die Karte Question for you mit zwei Eingabefeldern für die Preisliste und den kumulierten Jahresumsatz, einem Countdown und den Schaltflächen Skip und Submit"><figcaption><p>Der Assistent fragt nach dem, was fehlt. Geben Sie den Wert ein oder klicken Sie auf Skip (Überspringen).</p></figcaption></figure>

* **Wert eingeben und auf Submit (Senden) klicken:** Der Assistent verwendet ihn in der Prüfung.
* **Auf Skip klicken oder den Countdown ablaufen lassen:** Der Assistent macht mit dem weiter, was er hat, und nennt die Punkte, die er nicht prüfen konnte.

## So lesen Sie die Antwort

* **Öffnen Sie die Quellen.** Jede Zeile endet mit Chips für die verwendeten Dokumente. Klicken Sie auf einen Chip, um das Dokument neben dem Chat zu öffnen.
* **Korrigierte Zahlen sind eine Rechnung, keine Entscheidung.** Der Assistent sagt, mit welchen Preisen er gerechnet hat. Fehlt die Preisliste, rechnet er mit den Preisen der Rechnung und sagt, dass sie **nicht gegen den Vertrag bestätigt** sind.
* **„Nicht bestimmbar“ ist ein Ergebnis.** Die Jahresbonusstufe braucht den bisherigen Jahresumsatz, der meist nicht in den Dokumenten steht.
* **Der Wortlaut schwankt.** Dieselbe Frage kann mit etwas anderem Wortlaut und in anderer Zeilenfolge beantwortet werden. Es zählen die Werte und die Quellen. Prüfen Sie sie in den Dokumenten.

## Grenzen

* Der Assistent **gibt keine Zahlung frei** und entscheidet nicht, ob eine Rechnung richtig ist. Die Rechnung in DocBits bleibt der verbindliche Beleg, die Wissensdatenbank ist eine Arbeitskopie.
* **Einzelpreise lassen sich nur mit der Preisliste** Ihres Vertrags prüfen. Ohne sie sagt der Assistent „nicht in den Dokumenten“.
* Verglichen werden nur Dokumente in der Wissensdatenbank. Ihre ERP-Daten liest er nicht.
* Bei schlechten Scans, Handschrift oder Stempeln kann die Texterkennung eine Zahl falsch lesen. Prüfen Sie die Quelle.
* Er vergleicht Rechnungen **einzeln**. Für Fragen zu Mengen und Einheiten einer Rechnung gegenüber Bestellung, Wareneingang und Frachtbrief siehe [Mengeneinheiten-Abweichungen im Chat erklären lassen](uom-reconcile.md). Für die Dauer einer Rechnung siehe [Rechnungs-Durchlaufzeiten im Chat erklären lassen](invoice-processing-times.md).

## Verwandte Seiten

* [Zu einem Lieferanten fragen und den Beleg als Nachweis erhalten](ask-about-a-supplier.md)
* [Company Brain für Handel](industry-templates/trade.md)
