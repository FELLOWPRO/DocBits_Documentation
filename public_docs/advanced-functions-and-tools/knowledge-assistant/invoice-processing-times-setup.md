# Rechnungs-Durchlaufzeiten einrichten

Mit **Rechnungs-Durchlaufzeiten** kann Company Brain zu einer einzelnen Rechnung erklären, wo die Durchlaufzeit geblieben ist: Eingang, Anlage im System, Extraktion, Validierung, Freigabe, Export und Zahlung, jeweils mit Tagen. Diese Seite richtet sich an **Administratoren**. Ihre Benutzer finden Beispielfragen unter [Rechnungs-Durchlaufzeiten im Chat erklären lassen](invoice-processing-times.md).

Die Funktion ist ein Schalter **pro Organisation** und **standardmäßig aus**.

{% hint style="info" %}
Das hier beschriebene Verhalten haben wir am 28. November 2026 auf unserer DocBits-Local-Testinstallation gemessen. Wie sich die Funktion mit Ihren Rechnungen und in Ihrer Umgebung verhält, sagt diese Seite nicht.
{% endhint %}

## Einschalten

1. Öffnen Sie **Company Brain** → **Einstellungen** und wählen Sie den Reiter **Organisation**. Nur Administratoren sehen diesen Reiter.
2. Scrollen Sie zu **Funktionen**.
3. Schalten Sie **Rechnungs-Durchlaufzeiten** ein.

Die Einstellung gilt für die ganze Organisation. In der englischen Oberfläche heißt der Schalter **Invoice processing times**.

## Voraussetzungen

* **Rechnungsdaten und Verlauf liegen in DocBits vor.** Der Assistent berechnet die Zeiten aus dem Dokument-Verlauf, den Rechnungsdaten und dem Importzeitpunkt. Schritte, für die DocBits keinen Eintrag hat, erscheinen als „nicht erfasst“. Das kann bei manchen Rechnungen Freigabe, Export und Zahlung betreffen.
* **Für Vertragsangaben: Verträge in einer Wissensdatenbank.** Eine Angabe wie die Zahlungsfrist eines Rahmenvertrags **liest der Assistent aus den Verträgen** in einer Wissensdatenbank. Sie ist nicht als strukturiertes Feld hinterlegt. Bei Rechnungen ohne Vertrag antwortet der Assistent „kein strukturierter Vertrag“ und arbeitet nur mit den Rechnungsdaten. Möchten Ihre Benutzer ERP-Fälligkeiten mit Vertragsfristen vergleichen, laden Sie die Verträge zuerst in eine Wissensdatenbank hoch. Siehe [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md).

## Wer welche Rechnungen sieht

Die Funktion folgt der **Sub-Organisations-Sicht des fragenden Benutzers**. Rechnungen anderer Sub-Organisationen werden nicht gefunden: Der Assistent antwortet „keine Rechnung gefunden“ und gibt keinen Hinweis, ob die Rechnung existiert. Meldet ein Benutzer „keine Rechnung gefunden“ für eine Rechnung, die es gibt, arbeitet er deshalb oft in einer anderen Sub-Organisation.

## Was Sie nach dem Einschalten prüfen sollten

1. Fragen Sie im **Chat** mit dem Agenten **Smart Reasoning** zu **einer bekannten Rechnung** mit Rechnungsnummer oder Dokument-ID.
2. Vergleichen Sie jeden Schritt und seine Tage mit dem Verlauf der Rechnung in DocBits.
3. Prüfen Sie eine Rechnung ohne Vertrag: Sie sollten „kein strukturierter Vertrag“ sehen.
4. Prüfen Sie eine Rechnung mit Vertrag: Weichen Vertragsfrist und ERP-Fälligkeit ab, benennt der Assistent den Widerspruch.
5. Prüfen Sie als Benutzer **einer anderen Sub-Organisation**, dass die Rechnung nicht gefunden wird.

## Datenschutz

* Der Assistent arbeitet mit den Rechnungsdaten und dem Verlauf **Ihrer Organisation** und nur für die Rechnungen, die der fragende Benutzer sehen darf.
* Vertragsangaben werden aus Verträgen in einer Wissensdatenbank gelesen. Prüfen Sie, wer diese Wissensdatenbank öffnen darf, bevor Sie Verträge hineinlegen.

## Grenzen dieser Stufe

* **Keine Beträge.** Die Funktion erklärt Zeiten, keine Summen. Der Betrag eines Skontos fehlt; eine verpasste Skontofrist lässt sich nur über die Tage erkennen.
* **Eine Rechnung pro Frage.** Eine Auswertung über viele Rechnungen ist geplant und **nicht vorhanden**.
* **Nicht erfasste Schritte** erscheinen als „nicht erfasst“.
* **Der Freigeber als Person wird nicht ausgewertet.**
* **Kalendertage**, gerundet: 8,83 Tage Freigabe werden als 9 Tage genannt.

Siehe auch: [Rechnungs-Durchlaufzeiten im Chat erklären lassen](invoice-processing-times.md), [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md) und [Was Company Brain kann und was nicht](what-it-can-and-cannot-do.md).
