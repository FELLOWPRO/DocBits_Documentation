# DocBits Company Brain

DocBits Company Brain beantwortet Fragen aus **Ihren eigenen Dokumenten**, direkt im DocBits-Client. Jede Antwort nennt das Dokument, aus dem sie stammt. Ein Klick öffnet dieses Dokument neben der Antwort an der Stelle, an der die Information gefunden wurde. Sie müssen der Antwort nicht blind vertrauen: Sie öffnen die Quelle und prüfen sie.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/de.mp4" %}

_Demo mit erfundenen Daten · Deutsch · 1:23 Min. · FullHD_

[Video mit Untertiteln](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/de.html) · [Video herunterladen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/de.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/de.mp4" %}

_Company Brain: von gemeinsamem Wissen zur Agenten-Automatisierung · Deutsch · 2:24 Min._

[Company-Brain-Video herunterladen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/de.mp4)

<figure><img src="../../.gitbook/assets/ka-source-preview-de.png" alt="Chat-Antwort zu einem Nachtrag mit der Quellenvorschau rechts, die das gescannte Dokument und den Hinweis Auf Seite 1 gefunden zeigt"><figcaption><p>Eine Antwort mit ihrer Quelle: Das Dokument öffnet sich neben dem Chat.</p></figcaption></figure>

{% hint style="info" %}
Alle Beispiele in diesem Bereich verwenden **erfundene Demo-Daten**: fiktive Firmen, Dokumentnummern, Beträge und Werte. Sie zeigen nur, wie der Assistent arbeitet. Es sind keine Kundendaten und keine Zusage für Ergebnisse mit Ihren Dokumenten.
{% endhint %}

## Was Sie damit tun können

* **In ganzen Sätzen fragen.** Zum Beispiel: „Welches Zahlungsziel und welche Kündigungsfrist gelten für Liefervertrag LV-2607-9239?“ Sie erhalten den Wert und das Dokument, aus dem er gelesen wurde.
* **Mit der gültigen Fassung arbeiten.** Gibt es ein Dokument in zwei Fassungen, nennt der Assistent den Wert der neueren und sagt, welche Fassung sie ersetzt hat. Widersprechen sich zwei Dokumente, nennt er beide Werte mit ihren Quellen, statt einen auszuwählen.
* **„Nicht in den Unterlagen“ statt einer erfundenen Zahl bekommen.** Steht eine Information nicht in Ihren hochgeladenen Dokumenten, sagt der Assistent das. Damit können Sie arbeiten: Das Dokument fehlt.
* **Scans und Fotos von Dokumenten lesen.** Gescannte PDFs werden per Texterkennung gelesen und sind dann durchsuchbar und abfragbar.
* **In Ihrer Sprache fragen.** In unseren Tests folgte die Antwort der Sprache der Frage (getestet: Deutsch, Englisch und Französisch), auch wenn das Dokument in einer anderen Sprache geschrieben war.
* **Mit einer Branchenvorlage starten.** Ein Administrator schaltet eine Vorlage für acht Branchen ein und erhält fertige Wissensdatenbanken und Assistenten. Siehe [Branchenvorlagen](industry-templates/README.md).

## So funktioniert es in vier Schritten

1. **Ein Administrator schaltet Company Brain** für Ihre Organisation ein und, falls gewünscht, eine Branchenvorlage. Siehe [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md#company-brain-einschalten-administrator).
2. **Sie laden Dokumente** in eine Wissensdatenbank hoch (PDF, gescanntes PDF, Word, Excel, Markdown, Text, Fotos).
3. **Sie stellen im Chat eine Frage** und wählen einen Agenten. Siehe [Den richtigen Agenten wählen](choose-the-right-agent.md).
4. **Sie öffnen die Quelle** unter der Antwort und bestätigen den Wert im Dokument.

## Was Company Brain nicht ist

Company Brain ist eine **Recherchehilfe mit Quellen**. Es ersetzt nicht die Prüfung des Originals und entscheidet nicht für Sie.

* Company Brain gibt **keine Rechtsberatung** und trifft keine Freigabe-, Zahlungs- oder Compliance-Entscheidung.
* Company Brain ist **kein Archiv**. Ihr Archiv oder Dokumentenmanagementsystem bleibt der Ort für Originale.
* Company Brain **ersetzt keine Auswertungen und Dashboards in DocBits**. Summen, Listen und Filter über viele Dokumente („alle offenen Rechnungen über 10.000 EUR“) kommen aus dem DocBits-Dashboard und den extrahierten Feldern.
* Company Brain ist **kein validiertes System**. In regulierten Bereichen wie Life Sciences nutzen Sie es nur als Nachschlagehilfe.

Lesen Sie [Was Company Brain kann und was nicht](what-it-can-and-cannot-do.md), bevor Sie sich bei wichtigen Entscheidungen darauf verlassen.

## In diesem Bereich

| Seite | Wofür |
| --- | --- |
| [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md) | Klickweg für jede Aufgabe: einrichten, hochladen, fragen, Quellen prüfen, Wissensdatenbanken verwalten |
| [Den richtigen Agenten wählen](choose-the-right-agent.md) | Die integrierten Agenten verstehen und den passenden für Ihre Frage wählen |
| [Verbindungsarten prüfen](review-connection-types.md) | Die vom Assistenten für den Wissensgraphen vorgeschlagenen Verbindungsarten freigeben, ändern oder ablehnen und jede Entscheidung zurücknehmen |
| [Festlegen, woher eine Verbindung kommt](set-connection-source.md) | Eine Verbindungsart oder eine Art von Eintrag nur aus bestimmten Quellen zulassen, zum Beispiel Bestellungen nur aus der Tabelle |
| [Zu einem Lieferanten fragen und den Beleg als Nachweis erhalten](ask-about-a-supplier.md) | Fragen, was mit einem Lieferanten vereinbart wurde, und den Wert mit Klausel und Vertrag als Quelle erhalten |
| [Eine Rechnung gegen den Vertrag prüfen](check-invoice-against-contract.md) | Eine Rechnung mit Rahmenvertrag und Lieferschein vergleichen und jede Abweichung mit ihrer Quelle erhalten |
| [Mengeneinheiten-Abweichungen im Chat erklären lassen](uom-reconcile.md) | Fragen, warum Menge, Einheit oder Preis einer Rechnung von Bestellung, Wareneingang und Frachtbrief abweichen, und die Antwort lesen |
| [Rechnungs-Durchlaufzeiten im Chat erklären lassen](invoice-processing-times.md) | Fragen, warum eine Rechnung zu spät bezahlt wurde, und die Antwort mit Tagen je Schritt lesen |
| [Rechnungs-Durchlaufzeiten einrichten](invoice-processing-times-setup.md) | Administratoren: die Funktion pro Organisation einschalten und prüfen |
| [Mengeneinheiten-Abgleich einrichten](uom-reconcile-setup.md) | Administratoren: die Funktion pro Organisation einschalten, Stammdaten und Toleranzen prüfen |
| [Fehlerbehebung](troubleshooting.md) | Ein Symptom nachschlagen und die passende Maßnahme finden |
| [Was Company Brain kann und was nicht](what-it-can-and-cannot-do.md) | Grenzen verstehen und wissen, was getestet wurde |
| [Modelle, Grenzen und Glossar](models-limits-glossary.md) | Sehen, welche Arten von Modellen genutzt werden, wo der Wissensgraph liegt, welche Grenzen er hat und was die Begriffe bedeuten |
| [Websuche im Assistenten nutzen](web-search-use.md) | Benutzer: Fragen mit öffentlichem Informationsbedarf stellen, Quellen lesen und die Grenzen kennen |
| [Websuche aktivieren und steuern](web-search-admin.md) | Administratoren: die optionale Websuche einschalten, Rückfrage festlegen, Datenschutz und Grenzen verstehen |
| [Lieferkettenfälle im Chat untersuchen (Vorschau)](supply-chain-investigation-preview.md) | Sehen, was die Untersuchungsfunktionen zu Bestelländerungen, Wareneingängen, überfälligen Rechnungen, nicht abgerechneten Wareneingängen und Qualitätsfällen antworten, mit Beispieldaten |
| [Branchenvorlagen](industry-templates/README.md) | Sehen, was die Vorlage Ihrer Branche bietet, mit Beispielfragen |

{% hint style="warning" %}
Die Demo-Dokumente, mit denen wir getestet haben, sind kurz und sauber. Wie gut der Assistent mit Ihren Dokumenten arbeitet, zum Beispiel mit langen Verträgen, Handschrift oder schlechten Kopien, zeigt nur ein Pilot mit Ihren eigenen Dokumenten.
{% endhint %}
