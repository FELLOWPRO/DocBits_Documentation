# Erkennung von Duplikaten

## Dubletten erkennen und bewusst entscheiden

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-02-dubletten-de-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-02-dubletten-de-light-20261029.png" alt="Dubletten erkennen und bewusst entscheiden"></picture><figcaption><p>Dubletten erkennen und bewusst entscheiden</p></figcaption></figure>

Die Erkennung von Duplikaten schützt davor, dasselbe Dokument doppelt zu bezahlen oder zu buchen, zum Beispiel wenn ein Lieferant eine Rechnung per E-Mail und noch einmal per Post schickt. DocBits vergleicht die von Ihnen gewählten Felder innerhalb eines Zeitfensters mit anderen Dokumenten desselben Dokumenttyps und markiert Übereinstimmungen. Ein markiertes Dokument wird nicht automatisch archiviert oder gesperrt: Ein Benutzer vergleicht die Dokumente und entscheidet. Das Blockieren des Exports von Duplikaten ist ein eigener Schalter.

## Einstellungen öffnen

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Wählen Sie auf der Karte des Dokumenttyps, den Sie konfigurieren möchten, das **Zahnradsymbol**, um **Weitere Einstellungen** zu öffnen.
3. Klappen Sie **Duplikaterkennung** auf.

<figure><img src="../../../../../.gitbook/assets/dbdc660-duplicate-settings-off-de-20261011.png" alt="Weitere Einstellungen der Rechnung mit geöffnetem Abschnitt Duplikaterkennung und ausgeschalteten Erkennungsoptionen"><figcaption><p>Die Rechnungseinstellungen zeigen vier separate Schalter. Die Auswahl für Felder und Intervall erscheint, sobald die Erkennung aktiviert ist.</p></figcaption></figure>

## Festlegen, was als Duplikat gilt

1. Schalten Sie **Erkennung von doppelten Dokumenten** ein. Die Auswahlmenüs **Felder zur Erkennung von Duplikaten** und **Intervall zur Duplikaterkennung** erscheinen.
2. Wählen Sie die Felder aus, die übereinstimmen müssen. Bei einer Rechnung wählen Sie zum Beispiel **Lieferanten-ID** und **Rechnungsnummer**. Wählen Sie Felder, die dasselbe Dokument in Ihrem eigenen Prozess eindeutig kennzeichnen. Zu wenige Felder (zum Beispiel nur **Lieferanten-ID**) markieren viele echte Dokumente fälschlich als Duplikate; zu viele Felder (zum Beispiel inklusive Datum) lassen echte Duplikate durch, wenn ein Wert unterschiedlich gelesen wird.
3. Wählen Sie ein Intervall: **1 Monat**, **3 Monate (empfohlen)**, **6 Monate** oder **1 Jahr**. Ein längeres Intervall prüft einen breiteren Datumsbereich und kann länger laden.

DocBits speichert jede Änderung sofort. Bei Rechnungen bleiben die Auswahlmenüs für Felder und Intervall sichtbar, solange die Erkennung von doppelten Dokumenten oder die Erkennung doppelter Rechnungen aktiv ist. Erst wenn beide Schalter aus sind, verschwinden die Menüs.

<figure><img src="../../../../../.gitbook/assets/dbdc660-duplicate-settings-on-de-20261011.png" alt="Erkennung von doppelten Dokumenten aktiviert, mit Auswahlmenüs für Felder und Intervall"><figcaption><p>Aktivieren Sie die Erkennung, bevor Sie die Vergleichsfelder und das Zeitintervall auswählen.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/duplicate-comparison-fields-0102-de.png" alt="Geöffnete Feldauswahl mit markierter Rechnungsnummer und weiteren Optionen wie Liefertermin und Bestelldatum" width="350"><figcaption><p>Die Rechnungsnummer ist bereits ausgewählt. Wählen Sie weitere Felder nur dann aus, wenn deren Werte bei beiden Belegen übereinstimmen müssen.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc660-duplicate-interval-options-de-20261011.png" alt="Menü Intervall zur Duplikaterkennung mit einem Monat, drei Monaten, sechs Monaten und einem Jahr"><figcaption><p>Drei Monate sind im Menü als empfohlenes Intervall markiert.</p></figcaption></figure>

## Zusätzliche Schalter für Rechnungen

Für den Dokumenttyp **Rechnung** bietet der Abschnitt drei weitere, getrennte Schalter, jeweils als **Empfohlen** gekennzeichnet. Für andere Dokumenttypen werden sie nicht angezeigt. Aktivieren Sie nur das Verhalten, das Ihr Rechnungsprozess braucht.

| Schalter | Was passiert | Wann einsetzen |
| --- | --- | --- |
| **Erkennung doppelter Rechnungen** | Für Rechnungen, die noch in Bearbeitung sind (bereit zur Validierung, wartend auf Genehmigung oder wartend auf Export), werden verwandte Rechnungen desselben Lieferanten gesucht und zum Vergleich bereitgestellt. | Wenn Benutzer bei der Prüfung einer neuen Rechnung frühere Rechnungen desselben Lieferanten sehen sollen. |
| **Export doppelter Dokumente blockieren** | Ein als Duplikat markiertes Dokument kann nicht exportiert werden. Gesperrt wird nur das spätere Dokument, nicht das frühere. Der Export schlägt mit der Meldung fehl, dass das Dokument als Duplikat markiert ist und die Organisationseinstellungen den Export von Duplikaten nicht zulassen. | Wenn eine Doppelbuchung im ERP teuer wäre. Benutzer müssen das Duplikat vor dem Export klären (zum Beispiel archivieren); ein fälschlich markiertes Dokument wird so zurückgehalten, bis jemand entscheidet. |
| **Steuerfreie Zeile ignorieren** (standardmäßig ein) | Steuerfreie Rechnungszeilen werden beim Aufbau der Steuerzeilen für den Export ausgelassen. | Wenn Ihr ERP Steuerzeilen nur für besteuerte Beträge erwartet. Prüfen Sie einen Testexport, denn eine fehlende Steuerzeile ändert, was gebucht wird. |

## Ein markiertes Dokument prüfen

Wenn DocBits eine Übereinstimmung findet, zeigt die Zeile des Dokuments im **Dashboard** ein Duplikat-Symbol. Wählen Sie das Symbol, um die übereinstimmenden Datensätze im Seitenpanel zu vergleichen. Das Symbol erscheint nur, wenn eine Übereinstimmung vorliegt.

Wenn Sie ein markiertes Dokument öffnen, bietet die Duplikat-Warnung **View Duplicate**, **Proceed Anyway** und, falls das Dokument noch nicht archiviert wurde, **Archive** an. Prüfen Sie die übereinstimmenden Datensätze, bevor Sie eine Aktion wählen. Einen Leitfaden zur Dokumentenliste finden Sie im [Dashboard-Leitfaden](../../dashboard/README.md).

Vergleichen Sie bei der Prüfung vermuteter Duplikate Rechnungsnummer, Lieferant, Datum und Betrag. Nutzen Sie die Duplikat-Warnung und die Details der übereinstimmenden Dokumente, um zu entscheiden, was korrigiert werden muss.
