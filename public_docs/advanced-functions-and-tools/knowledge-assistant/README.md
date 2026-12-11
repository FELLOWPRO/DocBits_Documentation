# Company Brain

**Antwort finden. Wissen arbeiten lassen.**

Company Brain ist der Teil von DocBits, der mit Ihren eigenen Dokumenten arbeitet: Verträge, Zertifikate, Berichte, Handbücher, Protokolle und Scans. Sie fragen in ganzen Sätzen und erhalten die Antwort zusammen mit der Stelle im Original. Jede Antwort nennt das Dokument, aus dem sie stammt, und ein Klick öffnet dieses Dokument neben der Antwort. Sie müssen der Antwort nicht blind vertrauen. Sie öffnen die Quelle und prüfen sie.

Dann beginnt das Wissen zu arbeiten. Ein Agent übernimmt eine wiederkehrende Frage, eine Automatisierung liefert sie jeden Montag, und der Wissensgraph zeigt, was über Dokumente hinweg zusammengehört.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/de.mp4" %}

_Demo mit erfundenen Daten · Deutsch · 1:23 Min. · FullHD_

[Video mit Untertiteln](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/de.html) · [Video herunterladen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/de.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/de.mp4" %}

_Company Brain: von gemeinsamem Wissen zur Agenten-Automatisierung · Deutsch · 2:24 Min._

[Company-Brain-Video herunterladen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/de.mp4)

<figure><img src="../../.gitbook/assets/cb-chat-start-de.png" alt="Company Brain mit den Reitern Chat, Wissensdatenbank, Agenten, Automatisierungen, Werkzeuge, Gemeinsamer Bereich und Einstellungen und einem leeren Chat mit dem Eingabefeld"><figcaption><p>Company Brain im DocBits-Client: oben die Reiter, darunter ein leerer Chat.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-source-preview-de.png" alt="Chat-Antwort zu einem Nachtrag mit der Quellenvorschau rechts, die das gescannte Dokument und den Hinweis Auf Seite 1 gefunden zeigt"><figcaption><p>Eine Antwort mit ihrer Quelle: Das Dokument öffnet sich neben dem Chat.</p></figcaption></figure>

{% hint style="info" %}
Alle Beispiele in diesem Bereich verwenden **erfundene Demo-Daten**: fiktive Firmen, Dokumentnummern, Beträge und Werte. Sie zeigen nur, wie der Assistent arbeitet. Es sind keine Kundendaten und keine Zusage für Ergebnisse mit Ihren Dokumenten.
{% endhint %}

## Die Bausteine

| Baustein | Was es ist | Wo Sie es finden |
| --- | --- | --- |
| **Wissensbasis** | Ein Regal für Ihre Dokumente. DocBits liest sie, auch Scans und Fotos, und macht sie durchsuchbar. | Reiter **Wissensdatenbank**, siehe [Eine Wissensdatenbank einrichten](set-up-a-knowledge-base.md) |
| **Chat** | Das Gespräch. Sie fragen, der Agent schlägt nach und zeigt die Quelle jeder Antwort. | Reiter **Chat**, siehe [Chat mit Quellen](chat-with-sources.md) |
| **Agent** | Ein Spezialist mit festen Anweisungen und festen Wissensbasen. Es gibt integrierte Agenten, und Sie können eigene anlegen, auch aus einem Satz. | Reiter **Agenten**, siehe [Agenten](agents.md) |
| **Automatisierung** | Eine Aufgabe, die von selbst wiederkehrt, zum Beispiel ein Bericht jeden Montag um 07:00. | Reiter **Automatisierungen**, siehe [Automatisierungen](automations.md) |
| **Freigabe** | Der Assistent fragt, bevor er etwas ändert. Sie legen fest, wie weit er handeln darf. | **Einstellungen** → **Assistent**, siehe [Freigaben und Zugriffsstufen](approvals.md) |
| **Wissensgraph** | Eine Karte der Parteien, Verträge und Termine, die über Dokumente hinweg zusammengehören. Optional. | Reiter **Graph** einer Wissensbasis, siehe [Wissensgraph](knowledge-graph.md) |
| **Branchenvorlage** | Drei fertige Wissensbasen und drei Agenten für Ihre Branche. Es gibt neun Branchen. | **Einstellungen** → **Organisation**, siehe [Branchenvorlagen](industry-templates/README.md) |

## Was Sie damit tun können

* **In ganzen Sätzen fragen.** Zum Beispiel: „Welches Zahlungsziel und welche Kündigungsfrist gelten für Liefervertrag LV-2607-9239?“ Sie erhalten den Wert und das Dokument, aus dem er gelesen wurde.
* **Mit der gültigen Fassung arbeiten.** Gibt es ein Dokument in zwei Fassungen, nennt der Assistent den Wert der neueren und sagt, welche Fassung sie ersetzt hat. Widersprechen sich zwei Dokumente, nennt er beide Werte mit ihren Quellen, statt einen auszuwählen.
* **„Nicht in den Unterlagen“ statt einer erfundenen Zahl bekommen.** Steht eine Information nicht in Ihren hochgeladenen Dokumenten, sagt der Assistent das. Damit können Sie arbeiten: Das Dokument fehlt.
* **Scans und Fotos von Dokumenten lesen.** Gescannte PDFs werden per Texterkennung gelesen und sind dann durchsuchbar und abfragbar.
* **In Ihrer Sprache fragen.** In unseren Tests folgte die Antwort der Sprache der Frage (getestet: Deutsch, Englisch und Französisch), auch wenn das Dokument in einer anderen Sprache geschrieben war.
* **Einen Agenten in einem Satz beschreiben.** Company Brain schlägt die Wissensbasen und die Anweisungen vor. Siehe [Agenten](agents.md).
* **Eine Frage nach Zeitplan laufen lassen.** Siehe [Automatisierungen](automations.md).
* **Mit einer Branchenvorlage starten.** Ein Administrator schaltet eine Vorlage für eine von neun Branchen ein und erhält fertige Wissensbasen und Agenten. Siehe [Branchenvorlagen](industry-templates/README.md).

## So funktioniert es in vier Schritten

1. **Ein Administrator schaltet Company Brain** für Ihre Organisation ein und, falls gewünscht, eine Branchenvorlage. Siehe [Administration](administration.md).
2. **Sie laden Dokumente** in eine Wissensdatenbank hoch (PDF, gescanntes PDF, Word, Excel, Markdown, Text, Fotos).
3. **Sie stellen im Chat eine Frage** und wählen einen Agenten. Siehe [Chat mit Quellen](chat-with-sources.md).
4. **Sie öffnen die Quelle** unter der Antwort und bestätigen den Wert im Dokument.

Ist eine Frage es wert, wiederholt zu werden, legen Sie einen Agenten dafür an und eine Automatisierung, die ihn nach Zeitplan ausführt.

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
| [Was ist die DocBits Wissensdatenbank?](what-is-the-knowledge-base.md) | Die Wissensbasis als Regal für Ihre Dokumente verstehen |
| [Eine Wissensdatenbank einrichten](set-up-a-knowledge-base.md) | Typ, Indexierung, Beschreibung und Dokumentart beim Anlegen einer Wissensbasis wählen |
| [Chat mit Quellen](chat-with-sources.md) | Eine Frage stellen, einen Agenten wählen, die Quelle öffnen und lesen, was jede Antwort zeigt |
| [Agenten](agents.md) | Einen integrierten Agenten wählen, einen neuen Agenten in einem Satz beschreiben oder mehrere Agenten eine Aufgabe teilen lassen |
| [Automatisierungen](automations.md) | Eine Frage nach Zeitplan ausführen und das Ergebnis lesen |
| [Freigaben und Zugriffsstufen](approvals.md) | Festlegen, wie weit der Assistent handeln darf, und seine Änderungen freigeben oder ablehnen |
| [Wissensgraph](knowledge-graph.md) | Die Karte aus Parteien, Verträgen und Terminen einschalten und Fragen über Dokumente hinweg stellen |
| [Branchenvorlagen](industry-templates/README.md) | Sehen, was die Vorlage Ihrer Branche bietet, mit Beispielfragen |
| [Credits und Abrechnung](credits-and-billing.md) | Sehen, wie der Import von Dokumenten Credits verbraucht |
| [Administration](administration.md) | Administratoren: Company Brain, Vorlagen, Funktionen und Unterorganisationen einrichten |
| [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md) | Klickweg für jede Aufgabe |
| [Den richtigen Agenten wählen](choose-the-right-agent.md) | Die integrierten Agenten verstehen und den passenden für Ihre Frage wählen |
| [Verbindungsarten prüfen](review-connection-types.md) | Die vom Assistenten für den Wissensgraphen vorgeschlagenen Verbindungsarten freigeben, ändern oder ablehnen und jede Entscheidung zurücknehmen |
| [Festlegen, woher eine Verbindung kommt](set-connection-source.md) | Eine Verbindungsart oder eine Art von Eintrag nur aus bestimmten Quellen zulassen |
| [Mengeneinheiten-Abweichungen im Chat erklären lassen](uom-reconcile.md) | Fragen, warum Menge, Einheit oder Preis einer Rechnung von Bestellung, Wareneingang und Frachtbrief abweichen |
| [Rechnungs-Durchlaufzeiten im Chat erklären lassen](invoice-processing-times.md) | Fragen, warum eine Rechnung zu spät bezahlt wurde, und die Antwort mit Tagen je Schritt lesen |
| [Rechnungs-Durchlaufzeiten einrichten](invoice-processing-times-setup.md) | Administratoren: die Funktion pro Organisation einschalten und prüfen |
| [Mengeneinheiten-Abgleich einrichten](uom-reconcile-setup.md) | Administratoren: die Funktion pro Organisation einschalten, Stammdaten und Toleranzen prüfen |
| [Wissensbasen: was gelesen wird und wie Sie fragen](knowledge-bases-and-search.md) | Lernen, was DocBits aus einem Dokument liest und wie Sie nach einer genauen Zahl fragen |
| [Fehlerbehebung](troubleshooting.md) | Ein Symptom nachschlagen und die passende Maßnahme finden |
| [Was Company Brain kann und was nicht](what-it-can-and-cannot-do.md) | Grenzen verstehen und wissen, was getestet wurde |
| [Modelle, Grenzen und Glossar](models-limits-glossary.md) | Sehen, welche Arten von Modellen genutzt werden, wo der Wissensgraph liegt, welche Grenzen er hat und was die Begriffe bedeuten |
| [Websuche im Assistenten nutzen](web-search-use.md) | Benutzer: Fragen mit öffentlichem Informationsbedarf stellen und die Grenzen kennen |
| [Websuche aktivieren und steuern](web-search-admin.md) | Administratoren: die optionale Websuche einschalten, Datenschutz und Grenzen verstehen |

{% hint style="warning" %}
Die Demo-Dokumente, mit denen wir getestet haben, sind kurz und sauber. Wie gut der Assistent mit Ihren Dokumenten arbeitet, zum Beispiel mit langen Verträgen, Handschrift oder schlechten Kopien, zeigt nur ein Pilot mit Ihren eigenen Dokumenten.
{% endhint %}
