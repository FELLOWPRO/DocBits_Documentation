# Mengeneinheiten-Abgleich einrichten

Mit dem **Mengeneinheiten-Abgleich** kann Company Brain zu einer einzelnen Rechnung erklären, warum Menge, Einheit oder Preis nicht mit der Bestellung, dem Wareneingang oder dem Frachtbrief übereinstimmen. Er vergleicht die vier Belege Zeile für Zeile, rechnet sie auf eine Basiseinheit um und nennt den Umrechnungsfaktor mit seiner Quelle. Diese Seite richtet sich an **Administratoren**. Ihre Benutzer finden Beispielfragen unter [Mengeneinheiten-Abweichungen im Chat erklären lassen](uom-reconcile.md).

Die Funktion ist ein Schalter **pro Organisation** und **standardmäßig aus**. Sie liest nur; sie ändert keine Belege, Einheiten oder Faktoren.

{% hint style="info" %}
Wie sich die Funktion mit Ihren Belegen und in Ihrer Umgebung verhält, sagt diese Seite nicht. Die Beispiele auf der Benutzerseite sind erfundene Demo-Belege, deren Werte in den automatisierten Tests der Funktion nachgerechnet wurden.
{% endhint %}

## Einschalten

1. Öffnen Sie **Company Brain** → **Einstellungen** und wählen Sie den Reiter **Organisation**. Nur Administratoren sehen diesen Reiter.
2. Scrollen Sie zu **Funktionen**.
3. Schalten Sie **Mengeneinheiten-Abgleich** ein.

Die Einstellung gilt für die ganze Organisation. In der englischen Oberfläche heißt der Schalter **Unit of measure reconcile**.

## Voraussetzungen

Der Assistent kann nur vergleichen, was in DocBits vorhanden ist.

* **Rechnung.** Die Rechnung liegt in DocBits mit ihrer extrahierten Zeilentabelle vor (Artikelnummer, Menge, Einheit, Einzelpreis, Nettobetrag).
* **Bestellung.** Die Bestellung ist in DocBits verfügbar, zum Beispiel über die ERP-Synchronisation oder einen Import. Die Rechnung muss die Bestellnummer nennen, oder die ERP-Rechnung muss sie tragen.
* **Wareneingang und Frachtbrief.** Wareneingänge und Frachtbriefdaten sind in DocBits verfügbar, zum Beispiel über die ERP-Synchronisation oder einen Import. Ohne Wareneingang zeigt der Assistent eine Lücke und arbeitet mit der Basiseinheit des Artikelstamms, sofern es eine gibt.
* **Artikelstamm mit Basiseinheit und Faktor.** Die Bestellzeile trägt die Basiseinheit und den Umrechnungsfaktor des Artikels. Das ist die am meisten vertraute Quelle eines Faktors. Ohne sie leitet der Assistent einen Faktor aus der Lieferung ab oder nutzt die Standardtabelle für Gewicht und Volumen.
* **Toleranzen im Dokumenttyp INVOICE.** Möchten Sie eigene Toleranzen für Menge und Einzelpreis, konfigurieren Sie sie in den Einstellungen zum Bestellabgleich des Dokumenttyps **INVOICE** und aktivieren Sie die Toleranz dort. Ohne konfigurierte Toleranz gilt der Standard.

## Was Sie vor und nach dem Einschalten prüfen sollten

1. **Qualität der Stammdaten.** Ein fehlender Faktor führt zu **„Faktor nicht ermittelbar“**, und ein Faktor, der nur aus dem Wareneingang abgeleitet ist, führt zu **„nicht prüfbar“**. Prüfen Sie Basiseinheit und Faktor der Artikel, nach denen Ihre Benutzer fragen. Ein Faktor, der der Standardtabelle widerspricht (zum Beispiel 1 gal = 4,54609 l), wird als **Faktorkonflikt** gemeldet, und mit ihm wird nichts verglichen.
2. **Toleranzen.** Prüfen Sie, welche Toleranzen in Ihrer Organisation gelten. Der Assistent liest sie wie der Bestellabgleich: Toleranz des Artikels, dann die Einstellung des Dokumenttyps INVOICE (nur wenn die Toleranz dort aktiviert ist), und für die Summe die Gesamtbetrag-Toleranz des Dokumenttyps oder die Rundungseinstellungen. Ist nichts davon konfiguriert, gilt der **Standard** von 0,1 Prozent für Menge und Einzelpreis und 2,00 für die Summe. Die Antwort kennzeichnet ihn als **„Standard“**.
3. **Mit einer bekannten Rechnung testen.** Fragen Sie im **Chat** mit dem Agenten **Smart Reasoning** zu einer Rechnung, deren Bestellung, Wareneingang und Frachtbrief Sie kennen. Vergleichen Sie Menge, Einheit, Faktor und dessen Quelle mit den Belegen in DocBits.
4. **Eine passende Rechnung testen.** Eine Rechnung ohne Unterschiede muss keine Abweichung zeigen.
5. **Als Benutzer einer anderen Sub-Organisation testen.** Die Rechnung darf nicht gefunden werden.

## Wer welche Rechnungen sieht

Die Funktion folgt der **Sub-Organisations-Sicht des fragenden Benutzers**. Rechnungen anderer Sub-Organisationen werden nicht gefunden: Der Assistent antwortet, dass er keine Rechnung gefunden hat, und gibt keinen Hinweis, ob die Rechnung existiert. Bestellungen, Wareneingänge und Frachtbriefe werden innerhalb der Organisation und der Sub-Organisation der Rechnung gelesen. Meldet ein Benutzer „keine Rechnung gefunden“ für eine Rechnung, die es gibt, arbeitet er deshalb oft in einer anderen Sub-Organisation.

## Datenschutz

* Der Assistent arbeitet mit den Daten **Ihrer Organisation** und nur für die Rechnungen, die der fragende Benutzer sehen darf.
* Die Funktion **liest nur**. Sie schreibt nichts nach DocBits oder in Ihr ERP.
* Text aus Belegen wird auf **Codes** reduziert, zum Beispiel Artikelnummern, Einheiten und Belegnummern. Freitext wie Beschreibungen, Notizen und Namen wird nicht weitergegeben.
* Die Antwort nennt Beleg-IDs als Quellen. Wer die Antwort sieht, sieht diese IDs.

## Grenzen dieser Stufe

* **Eine Rechnung pro Frage.** Eine Auswertung über viele Rechnungen gibt es nicht.
* **Nur Rechnungen.** Für andere Dokumenttypen, zum Beispiel Lieferscheine, findet die Funktion keinen Ausgangspunkt.
* **Höchstens 50 Rechnungszeilen und 5 Bestellungen pro Frage.** Die Antwort zeigt, was ausgelassen wurde („gaps“).
* **Teillieferungen, Teilrechnungen und Gutschriften** werden nicht als Abweichung bewertet. Zeilen mit negativer Menge oder negativem Betrag werden nicht verglichen.
* **Währung.** Weicht die Währung der Rechnung von der der Bestellung ab oder ist sie unbekannt, sind Preis und Summe nicht vergleichbar.
* **Mehrdeutige Zahlen** wie „12,500“ werden nicht geraten und nicht verglichen.
* **Keine Pflege von Faktoren.** Die Funktion ändert keine Faktoren, Einheiten oder Toleranzen. Vorschläge zur Korrektur gehören nicht zu dieser Funktion.
* **Der Match-Grund** stammt aus dem Protokoll des Bestellabgleichs. Hat DocBits für eine Zeile nichts protokolliert, sagt die Antwort „nicht protokolliert“.

Siehe auch: [Mengeneinheiten-Abweichungen im Chat erklären lassen](uom-reconcile.md), [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md) und [Was Company Brain kann und was nicht](what-it-can-and-cannot-do.md).
