# Company Brain

[Company Brain unter macOS und Windows installieren](install-company-brain.md)

[12 Praxisfälle mit mehreren Agenten](multi-agent-use-cases.md)

[Multi-Agenten im Einsatz](multi-agent.md)

**Wenn die erfahrenste Kollegin geht**

Am Freitag verabschiedet sich die Serviceleiterin in den Ruhestand. Am Montag fragt ein Kunde, wann er mit einer Antwort zur „Blauen Sieben“ rechnen kann. Die neue Kollegin kennt weder den Spitznamen noch die Ausnahme im Servicevertrag.

[Lernpfad · Wissen weitergeben](knowledge-transfer.md) · [Kanzlei und Vertragsprüfung](industry-templates/legal-and-contracts.md)

{% file src="../../.gitbook/assets/Company-Brain-12-de.zip" %}
Übungspaket herunterladen · zwölf fiktive PDFs in vier Ordnern
{% endfile %}

**Reichen die Nachweise für Pumpe 7 im Mai?**

Der Einkauf findet ein Prüfzertifikat, das am 30. April endet. Wer allein nach Ablaufdaten sucht, übersieht einen zweiten Nachweis. Auch im Datenblatt steht ein Materialzertifikat, und dieses Zertifikat hat kein Enddatum. Der Einkauf muss also **eine Erneuerung anfragen und ein fehlendes Datum klären**.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/de.mp4" %}

[Film mit deutschen Untertiteln](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/de.html) · [Neun weitere Beispiele aus Ihrer Branche](industry-templates/README.md)

## Mit drei Dokumenten ausprobieren

Verwenden Sie den **1. April 2027** als Stichtag. Laden Sie diese fiktiven Dateien herunter und legen Sie alle drei in derselben Wissensdatenbank ab.

* [Datenblatt P7](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/de/P7.pdf) nennt den Lieferanten Demo Nord und die beiden benötigten Nachweise.
* [Prüfzertifikat Z17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/de/Z17.pdf) nennt ein Ablaufdatum.
* [Materialzertifikat Z18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/de/Z18.pdf) nennt den Werkstoff und enthält kein Ablaufdatum.

### So hilft die Wissensdatenbank bei der Antwort

Legen Sie unter **Knowledge Base** eine [dokumentenbasierte Wissensdatenbank](set-up-a-knowledge-base.md) namens „Lieferanten“ an. Wählen Sie unter **Advanced** **RAG Search** und **Wiki** gemeinsam, solange die Wissensdatenbank noch leer ist. Für dieses Beispiel schalten Sie zusätzlich den [Wissensgraphen](knowledge-graph.md) für Ihre Organisation und die Beziehungsextraktion für diese Wissensdatenbank ein. Laden Sie die Dateien hoch und warten Sie, bis sie verarbeitet sind.

| Teamfrage | Wie Company Brain hilft | Was Sie prüfen |
| --- | --- | --- |
| „Wann endet Z17?“ | **RAG** steht für *Retrieval-Augmented Generation*. Die Suche holt passende Textstellen und gibt sie dem Sprachmodell für die Antwort im [Chat](chat-with-sources.md) mit. | Öffnen Sie Z17 auf Seite 1 und lesen Sie das Feld „Gültig bis“. |
| „Was liefert Demo Nord?“ | Das **Wiki** erstellt verlinkte Themenseiten. Eine neue Kollegin kann sich über Lieferant und Produkt informieren und zu den Unterlagen wechseln. | Prüfen Sie die Details in den verlinkten Originalen. |
| „Was brauchen wir noch für diese Pumpe?“ | Der **Graph** kann Demo Nord mit P7 und P7 mit Z17 und Z18 verbinden. So entdecken Sie auch den zweiten Nachweis, wenn Sie bisher nur die Nummer Z17 kannten. | Vergleichen Sie die erkannten Beziehungen mit dem Datenblatt. Eine Verbindung kann fehlen. |

### Die Prüfung für das ganze Team wiederholbar machen

Für eine einzelne Frage genügt der Chat. Damit jeder im Team bei der nächsten Pumpe auch fehlende Daten prüft, wählen Sie **Agents → Create Agent**. Nennen Sie den [Agenten](agents.md) „Nachweisprüfer“, wählen Sie die Wissensdatenbank „Lieferanten“ und speichern Sie diese Anweisung unter **Prompts**.

> Nutze nur die Wissensdatenbank Lieferanten. Ermittle für das angefragte Produkt alle laut Datenblatt nötigen Nachweise. Prüfe jeden Nachweis zum angegebenen Stichtag. Liste Ablaufdaten der nächsten 30 Tage und fehlende Angaben getrennt auf. Nenne Produkt, Zertifikats-ID, Befund, Quelldatei und Seite. Kennzeichne fehlende Dokumente. Erfinde kein Datum.

Wählen Sie **Nachweisprüfer** im Chat und fragen Sie „Prüfe P7 zum 1. April 2027.“ Vergleichen Sie die Antwort mit dieser **erwarteten Prüfliste**.

| Nachweis | Beleg | Nächster Schritt |
| --- | --- | --- |
| Z17 läuft innerhalb von 30 Tagen ab | Z17.pdf, Seite 1, gültig bis 30. April 2027 | Erneuerung für Mai anfragen |
| Z18 hat kein Enddatum | Z18.pdf, Seite 1, keine Angabe zur Gültigkeit | Gültigkeit beim Lieferanten klären. Ein fehlendes Datum belegt keinen Ablauf. |

### Dieselbe Prüfung jeden Montag ausführen

Wählen Sie **Automations → New automation**. Tragen Sie als Aufgabe ein: „Frage den Nachweisprüfer jeden Montag um 7 Uhr, P7 zum Tag des Laufs zu prüfen. Zeige offene Punkte mit Quellen.“ Wählen Sie die Zeitzone des Teams und **Read only**. Testen Sie mit **Run now** und prüfen Sie das Ergebnis im Verlauf, bevor Sie den [Zeitplan](automations.md) aktivieren.

Der Einkauf kann jetzt jede Woche mit den offenen Punkten beginnen. Bei einem neuen Zertifikat aktualisiert das Team die Wissensdatenbank. Die Prüfregeln bleiben beim Agenten. Wer einen Nachweis anfordert oder die Pumpe freigibt, entscheidet weiterhin das Team.

## Weitere Einführungen

**Wie wird aus einer Frage eine wöchentliche Prüfung?**

Fragen Sie im Chat nach den fälligen Nachweisen und öffnen Sie die Quelle in der Wissensbasis. Das Wiki liefert den Kontext, der Wissensgraph zeigt die Verbindungen. Geben Sie einem eigenen Agenten dieselbe Prüfaufgabe und testen Sie das Ergebnis, bevor Sie einen Zeitplan einrichten.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/de.mp4" %}

_Company Brain · Deutsch · 2:24_

[In der Videothek ansehen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/de/759f88586592e18a/index.html?v=company-brain-overview) · [Company-Brain-Video herunterladen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/de.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/de.mp4" %}

_Demo mit erfundenen Daten · Deutsch · 1:23 Min. · FullHD_

[Video mit Untertiteln](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/de.html) · [Video herunterladen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/de.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/de.mp4" %}

_DocBits Company Brain in 78 Sekunden: von verstreuten Dokumenten zu Antworten mit Quellen · Demo mit erfundenen Daten · Deutsch · 1:18 Min. · FullHD_

[Video herunterladen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/de.mp4)

<figure><img src="../../.gitbook/assets/cb-chat-start-de.png" alt="Company Brain with the tabs Chat, Knowledge Base, Agents, Automations, Toolbox, Shared Space and Settings, and an empty chat with the input field"><figcaption><p>Company Brain im DocBits-Client: oben die Reiter, darunter ein leerer Chat.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-source-preview-de.png" alt="Chat answer about a change order with the source preview on the right showing the scanned document and the note Found on page 1"><figcaption><p>Eine Antwort mit ihrer Quelle: Das Dokument öffnet sich neben dem Chat.</p></figcaption></figure>

{% hint style="info" %}
Alle Beispiele in diesem Bereich verwenden **erfundene Demo-Daten**: fiktive Firmen, Dokumentnummern, Beträge und Werte. Sie zeigen nur, wie der Assistent arbeitet. Es sind keine Kundendaten und keine Zusage für Ergebnisse mit Ihren Dokumenten.
{% endhint %}

## Die Bausteine

| Baustein | Was es ist | Wo Sie es finden |
| --- | --- | --- |
| **Knowledge base** | Ein Regal für Ihre Dokumente. DocBits liest sie, auch Scans und Fotos, und macht sie durchsuchbar. | Reiter **Knowledge Base**, siehe [Eine Wissensdatenbank einrichten](set-up-a-knowledge-base.md) |
| **Chat** | Das Gespräch. Sie fragen, der Agent schlägt nach und zeigt die Quelle jeder Antwort. | Reiter **Chat**, siehe [Chat mit Quellen](chat-with-sources.md) |
| **Agent** | Ein Spezialist mit festen Anweisungen und festen Wissensbasen. Es gibt integrierte Agenten, und Sie können eigene anlegen, auch aus einem Satz. | Reiter **Agents**, siehe [Agenten](agents.md) |
| **Automation** | Eine Aufgabe, die von selbst wiederkehrt, zum Beispiel ein Bericht jeden Montag um 07:00. | Reiter **Automations**, siehe [Automatisierungen](automations.md) |
| **Approval** | Der Assistent fragt, bevor er etwas ändert. Sie legen fest, wie weit er handeln darf. | **Settings** → **Assistant**, siehe [Freigaben und Zugriffsstufen](approvals.md) |
| **Knowledge graph** | Eine Karte der Parteien, Verträge und Termine, die über Dokumente hinweg zusammengehören. Optional. | Reiter **Graph** einer Wissensbasis, siehe [Wissensgraph](knowledge-graph.md) |
| **Industry template** | Drei fertige Wissensbasen und drei Agenten für Ihre Branche. Es gibt neun Branchen. | **Settings** → **Organisation**, siehe [Branchenvorlagen](industry-templates/README.md) |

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
Die Demo-Dokumente, mit denen wir getestet haben, sind kurz und sauber. Wie gut der Assistent mit Ihren Dokumenten arbeitet, zum Beispiel mit langen Verträgen, Handschrift oder schlechten Kopien, zeigt nur ein Pilot mit Ihren eigenen Dokumenten. Prüfen Sie die Antworten an den Originalen.
{% endhint %}
