# Lieferketten-Untersuchungen einrichten

Mit den **Lieferketten-Untersuchungen** kann der Wissensassistent Fragen zu einer Bestellzeile, zu Wareneingängen, zum UVR-Saldo (Wareneingang ohne Rechnung), zu überfälligen Rechnungen sowie zu Lieferantenchargen und SCARs aus den Belegen beantworten. Diese Seite richtet sich an **Administratoren**. Ihre Benutzer finden Beispielfragen unter [Einkauf, Wareneingang, Kreditoren und Lieferantenqualität im Chat untersuchen](supply-chain-investigations.md).

Die Funktion ist ein Schalter **pro Organisation** und **standardmäßig aus**. Sie liest nur. Sie bucht nichts, zahlt nichts, kontaktiert keinen Lieferanten und ändert keinen Beleg.

{% hint style="warning" %}
**In dieser Stufe nur Demodaten.** Die fünf Untersuchungen lesen einen **erfundenen Demo-Datensatz** (Marker `DEMO-SCM`). Es gibt **keine Live-Anbindung** an Infor ERP / SAP oder eine andere ERP-Quelle. Das Einschalten der Funktion sorgt **nicht** dafür, dass sie Ihre eigenen Bestellungen, Wareneingänge oder Rechnungen auswertet. Diese Seite beschreibt nicht, wie sich die Funktion mit Ihren Daten verhielte.
{% endhint %}

## Einschalten

1. Öffnen Sie **Einstellungen** → **Module** → **Dokumentenintegration**.
2. Öffnen Sie die Karte **Wissensassistent** und gehen Sie zu **Funktionen**.
3. Schalten Sie den Eintrag für die Lieferketten-Untersuchungen ein.

Die Einstellung gilt für die ganze Organisation. Ein Schalter deckt alle fünf Untersuchungen ab.

## Voraussetzungen

Alle Punkte müssen zutreffen. Fehlt einer, ist die Funktion nicht verfügbar, und der Assistent antwortet ohne sie.

* **Der Wissensassistent ist eingeschaltet** für die Organisation.
* **Der fragende Benutzer ist aktives Mitglied** der Organisation und, wenn er in einer arbeitet, der Sub-Organisation.
* **Der Schalter für die Lieferketten-Untersuchungen ist an** für die Organisation. Er wird auf Organisationsebene gelesen, nicht in einer Sub-Organisation.
* **Die Demodaten sind für Ihre Organisation freigegeben.** Der Demo-Datensatz läuft nur auf Test- und Local-Umgebungen, und nur, nachdem der **Betreiber der Umgebung** ihn für die Plattform erlaubt und Ihrer Organisation zugewiesen hat. Das können Sie in den Kundeneinstellungen nicht selbst setzen. Hat Ihre Organisation keine Demodaten zugewiesen, wird jede Frage mit „nichts gefunden“ beantwortet (siehe unten).

In Ihren Belegen, Stammdaten oder Toleranzen müssen Sie nichts vorbereiten. In dieser Stufe lesen die Untersuchungen sie nicht.

## Organisation und Sub-Organisation

* Eine **Sub-Organisation folgt ihrer Organisation**, es sei denn, der Betreiber hat dieser Sub-Organisation etwas anderes zugewiesen. Eine abweichende Zuweisung überschreibt für diese Sub-Organisation den Wert der Organisation.
* Die Sicht der **ganzen Organisation** sieht die ganze Demo-Organisation. Die Sicht einer **Sub-Organisation** sieht nur die Demo-Sub-Organisation.
* Demodaten einer anderen Organisation sind **nicht sichtbar**. Der Demo-Datensatz enthält zur Prüfung eine zweite, getrennte Organisation. Sie darf in den Antworten der ersten nicht auftauchen.

## Was bei fehlenden Daten passiert

Hat die Organisation keine Daten für die Untersuchungen, zum Beispiel weil die Demodaten nicht zugewiesen sind, ist die Antwort **dieselbe** wie bei einem Datensatz, den es nicht gibt. Der Assistent sagt, dass er nichts gefunden hat. Die Antwort verrät nicht, ob die Organisation überhaupt einen Datensatz hat, und sagt nicht, warum nichts gefunden wurde.

Dieselbe kurze Antwort erscheint bei einer Referenz, die es nicht gibt, zum Beispiel einer unbekannten Bestellnummer. Erhält ein Benutzer „nichts gefunden“ für eine Referenz, die es geben sollte, prüft er zuerst die Referenz und fragt dann Sie, ob die Demodaten der betreffenden Organisation und Sub-Organisation zugewiesen sind.

## Was Sie nach dem Einschalten prüfen sollten

1. Fragen Sie im **Chat**: „Was sagen die Belege zu Bestellung PO-SALT-001, Zeile 1?“ Sie sollten 1.000 lb in Revision 1, 2.000 lb in Revision 2 und eine veraltete Bestätigung sehen.
2. Fragen Sie zur **UVR** mit älter als 30 Tage. In den Demodaten ist nur 500 USD strikt älter als 30 Tage.
3. Fragen Sie nach einer **Referenz, die es nicht gibt**. Der Assistent muss sagen, dass er nichts gefunden hat.
4. Prüfen Sie als Benutzer einer Organisation **ohne Demodaten**, dass die Demo-Bestellungen nicht gefunden werden.
5. Schalten Sie die Funktion **aus** und fragen Sie erneut. Der Assistent darf die Untersuchungen nicht mehr nutzen.

## Fehlerbilder

| Was der Benutzer sieht | Wahrscheinliche Ursache | Was zu tun ist |
| --- | --- | --- |
| Der Assistent sagt bei jeder Referenz, er habe nichts gefunden | Der Organisation oder Sub-Organisation sind keine Demodaten zugewiesen, oder die Plattform erlaubt die Demodaten nicht | Fragen Sie den Betreiber Ihrer Umgebung. |
| Der Assistent nutzt die Untersuchungen gar nicht | Der Schalter ist aus, der Wissensassistent ist aus, oder der Benutzer ist kein aktives Mitglied | Prüfen Sie den Schalter, den Wissensassistenten und den Benutzer. |
| Der Assistent sagt, er habe die Daten nicht lesen können | Ein vorübergehender Fehler, zum Beispiel eine Datenquelle, die nicht gelesen werden konnte | Erneut versuchen. Bleibt es, wenden Sie sich an den Support. |
| Fragen werden kurz abgelehnt | Mehr als 30 Fragen pro Minute für die Organisation auf einer Serverinstanz | Eine Minute warten und erneut fragen. |
| Der Assistent fragt, welchen Datensatz Sie meinen | Mehrere Datensätze passen, zum Beispiel eine Bestellung mit mehreren Zeilen | Zeilennummer oder genauere Referenz nennen. |

Der genaue Wortlaut dieser Meldungen im Chat ist durch diese Seite nicht festgelegt.

## Datenschutz

* Die Untersuchungen arbeiten nur mit den Daten **Ihrer Organisation** und nur für den fragenden Benutzer. Jeder Aufruf prüft Organisation, Benutzer und Sub-Organisation erneut.
* Sie **lesen nur**. Sie schreiben nichts nach DocBits oder in ein ERP.
* Jede Antwort wird als Ereignis protokolliert, mit dem Namen der Untersuchung, Organisation, Sub-Organisation, Benutzer, Ergebnis und Dauer. Das Ereignis enthält **keine Parameter der Frage und keine Belegdaten**.
* Die Antwort nennt Beleg-IDs als Quellen. Wer die Antwort sieht, sieht diese IDs.

## Grenzen dieser Stufe

* **Nur Demodaten.** Keine Live-Anbindung an Infor ERP / SAP oder andere Quellen. Kein Import eigener Daten.
* **Nur lesend.** Eine Charge sperren, einen Lieferanten kontaktieren und einen Anspruch einreichen erscheinen als Entwürfe, über die eine Person entscheidet. Nichts wird ausgeführt.
* **Versicherung bleibt unbestätigt.** Der Status gilt nur dann als bestätigt, wenn die Daten eine Deckungsreferenz nennen.
* **Keine erfundenen Schwellen.** Die Untersuchungen zitieren eine hinterlegte Sperrregel oder sagen, dass keine hinterlegt ist. Sie bewerten einen Verzug nicht als zu lang oder zu kurz.
* **Analysedatum aus den Daten.** Ohne Datum in der Frage gilt das Datum des Datensatzes (28. November 2026 bei den Demodaten), nie die Systemuhr.
* **Begrenzung der Anfragen.** 30 Fragen pro Minute pro Organisation und Serverinstanz.
* **Eine Frage, eine Referenz.** Bestellnachweis und Wareneingangsstatus arbeiten auf einer Bestellzeile. Eine Liste über viele Bestellungen gehört nicht zu diesen beiden Untersuchungen.
* **Keine Zusicherung.** Diese Seite sagt nichts über Vollständigkeit oder Richtigkeit der Antworten für Ihre eigenen Daten.

Siehe auch: [Einkauf, Wareneingang, Kreditoren und Lieferantenqualität im Chat untersuchen](supply-chain-investigations.md), [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md) und [Was er kann und was nicht](what-it-can-and-cannot-do.md).
