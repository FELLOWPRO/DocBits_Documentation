# Company Brain

**Welche Rechnung braucht eine Rückfrage? Was hat die Gegenseite tatsächlich angeboten? Wählen Sie eine Aufgabe und vergleichen Sie die Antwort mit dem Original.**

**Drei Übungen zum Mitmachen** · [Rechnung abgleichen](#rechnung-abgleichen) · [Nachweise für P7 prüfen](#p7-im-mai) · [Musterakte für Kanzleien](industry-templates/legal-and-contracts.md)

**Welche Funktion brauche ich?** Für eine einzelne Frage hängen Sie die Belege im Chat an. Soll das Team dieselben Unterlagen wiederholt befragen, legen Sie eine Wissensbasis an. RAG sucht Textstellen, das Wiki bündelt Themen und der Graph zeigt Verbindungen. Ein Agent hält die Prüfschritte fest. Eine Automatisierung führt sie nach Zeitplan aus.

Die folgenden Beispiele verwenden fiktive Daten. Die Screenshots zeigen echte Testläufe. Laden Sie jeweils nur die Dateien eines Falls in einen neuen Chat. Antworten können anders formuliert sein. Vergleichen Sie deshalb die Beträge, Daten und Fundstellen mit den PDFs.

## Was möchten Sie heute prüfen?

| Aufgabe | Frage an Company Brain | Nächster Schritt |
| --- | --- | --- |
| [Buchhaltung](invoice-processing-times.md) | Wo blieb eine Rechnung liegen? | Die längste Wartezeit mit der zuständigen Stelle klären. |
| [Handel](industry-templates/trade.md) | Welche Verpackungseinheit gilt, wenn zwei Datenblätter 123 und 84 Stück nennen? | Beide Stellen öffnen und vor der Bestellung nachfragen. |
| [Service](industry-templates/mechanical-engineering.md) | Wie schnell kommt das Ersatzteil laut Original und Kopie? | Die Abweichung von 18 und drei Tagen vor einer Zusage klären. |
| [Qualitätsmanagement](industry-templates/food.md) | Welche Version des IFS-Zertifikats nennt 78,6 %? | Version und Prüfergebnis zusammen für das Audit festhalten. |
| [Logistik](industry-templates/transport.md) | Was ist im Frachtbrief zum Schaden vermerkt? | Den Wortlaut sichern und die Ursache getrennt prüfen. |
| [Bauleitung](industry-templates/construction.md) | Wie unterscheiden sich die Vertragsfassungen bei der Vertragsstrafe? | Die maßgebliche Fassung vor der Berechnung klären. |
| [Pharma](industry-templates/life-sciences.md) | Welches Datum steht im Bericht mit dem Status „gültig“? | Für die Prüfung einen aktuellen Nachweis anfordern. |
| [Einkauf](knowledge-graph.md) | Welche Lieferanten und Nachweise gehören zum selben Produkt? | Die Verbindungen im Graphen verfolgen und am Beleg prüfen. |
| [Teamleitung](agents.md) | Wie kann das Team eine gute Prüfung wiederholen? | Quellen, Prüfschritte und Ausgabeformat in einem Agenten hinterlegen. |
| [Rechtsanwältinnen und Rechtsanwälte](industry-templates/legal-and-contracts.md) | Was bietet die Gegenseite an und unter welchem Vorbehalt? | Die drei PDFs der Musterakte öffnen und einen Aktenvermerk vorbereiten. |

## Rechnung abgleichen

Die Rechnung für 20 Dichtungen liegt zur Freigabe vor. Der Einkauf hat einen Stückpreis vereinbart. Muss die Buchhaltung wegen der Menge oder wegen des Preises nachfragen?

[Übung RE-2026-042 herunterladen · Rahmenvertrag, Bestellung und Rechnung als ZIP](../../.gitbook/assets/RE-2026-042-de.zip)

Entpacken Sie das ZIP. Öffnen Sie **Company Brain → Chat → Neuer Chat**. Hängen Sie über die Büroklammer die drei PDFs A, B und C an. Kopieren Sie die Frage in den Chat.

> Vergleiche die drei PDFs zu RE-2026-042. Zeige Menge, Einzelpreis und Nettosumme je Beleg in einer Tabelle mit Fundstelle. Wie hoch ist die Abweichung zur Bestellung und was muss die Buchhaltung klären? Antworte kurz.

<figure><img src="../../.gitbook/assets/cb-finance-question-de.png" alt="Die drei angehängten PDFs und die Frage nach der Preisabweichung vor dem Absenden."><figcaption><p>Die drei angehängten PDFs und die Frage nach der Preisabweichung vor dem Absenden.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-finance-answer-de.png" alt="Die Menge stimmt. Die Tabelle zeigt 48 Euro je Stück in der Bestellung und 52 Euro auf der Rechnung."><figcaption><p>Die Menge stimmt. Die Tabelle zeigt 48 Euro je Stück in der Bestellung und 52 Euro auf der Rechnung.</p></figcaption></figure>

**So prüfen Sie die Antwort.** Vergleichen Sie Abschnitt 2 in A mit der Bestellposition in B und Position 1 in C. Die Rechnung liegt um **20 × (52 € − 48 €) = 80 € netto** über der Bestellung. Klären Sie vor der Freigabe, ob eine Preisänderung genehmigt wurde. Die drei Dateien enthalten dafür keinen Beleg.

**Für die nächste Rechnung** können Sie einem [Agenten](agents.md) dieselben Prüfschritte vorgeben. Lassen Sie ihn Mengen- und Preisabweichungen getrennt ausweisen und bei fehlender Bestellung den Vergleich offenlassen. [Wo die Bearbeitung einer Rechnung Zeit kostet](invoice-processing-times.md), ist eine eigene Frage.

## P7 im Mai

**Reichen die Nachweise für Pumpe 7 im Mai?**

Der Einkauf findet ein Prüfzertifikat, das am 30. April endet. Ein zweiter Nachweis steht nur im Datenblatt der Pumpe. Wer allein nach Ablaufdaten sucht, übersieht ihn leicht, denn sein Zertifikat nennt gar kein Datum. Der Einkauf muss also **eine Erneuerung anfragen und eine Gültigkeit klären**.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/de.mp4" %}

[Film mit deutschen Untertiteln](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/de.html) · [Neun weitere Beispiele aus Ihrer Branche](industry-templates/README.md)

### Übungsdateien herunterladen

Verwenden Sie für den Test den **1. April 2027** als Stichtag. Laden Sie die drei fiktiven Dateien herunter und legen Sie sie gemeinsam in einer eigenen Wissensdatenbank ab.

* [Datenblatt P7](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/de/P7.pdf) nennt den Lieferanten Demo Nord und die beiden benötigten Nachweise.
* [Prüfzertifikat Z17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/de/Z17.pdf) nennt ein Ablaufdatum.
* [Materialzertifikat Z18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/de/Z18.pdf) nennt den Werkstoff und enthält kein Ablaufdatum.

### Einmalige Prüfung im Chat

Hängen Sie P7.pdf, Z17.pdf und Z18.pdf an einen neuen Chat an. Vergleichen Sie die Antwort mit dem Datenblatt und **beiden** Zertifikaten.

> Reichen die Nachweise für Pumpe P7 im Mai 2027? Stichtag ist der 1. April 2027. Nutze nur die drei PDFs. Zeige je Nachweis Quelle, Gültigkeit und nächsten Schritt in einer kurzen Tabelle. Trenne abgelaufen von unbekannt.

<figure><img src="../../.gitbook/assets/cb-pump-question-de.png" alt="Das Datenblatt und beide Zertifikate liegen im selben Chat. Die Frage trennt den Stichtag vom geplanten Einsatz im Mai."><figcaption><p>Das Datenblatt und beide Zertifikate liegen im selben Chat. Die Frage trennt den Stichtag vom geplanten Einsatz im Mai.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-pump-answer-de.png" alt="Z17 gilt am 1. April noch und reicht für Mai nicht aus. Bei Z18 bleibt die Gültigkeit offen."><figcaption><p>Z17 gilt am 1. April noch und reicht für Mai nicht aus. Bei Z18 bleibt die Gültigkeit offen.</p></figcaption></figure>

**Zwei verschiedene Rückfragen an den Lieferanten.** Fordern Sie für Z17 einen Nachweis für Mai an. Lassen Sie sich für Z18 den Gültigkeitszeitraum bestätigen. Ein fehlendes Datum ist kein Beleg für einen Ablauf.

### Was die Wissensdatenbank zur Antwort beiträgt

Legen Sie unter **Wissensdatenbank** eine [dokumentenbasierte Wissensdatenbank](set-up-a-knowledge-base.md) namens „Lieferanten“ an. Unter **Erweitert** können Sie **RAG-Suche** und **Wiki** gemeinsam wählen. Legen Sie die Indexierung fest, solange die Wissensdatenbank leer ist. Für das Beispiel schalten Sie zusätzlich den [Wissensgraphen](knowledge-graph.md) in der Organisation und die Beziehungsextraktion in der Wissensdatenbank ein. Laden Sie dann die Dateien hoch und warten Sie die Verarbeitung ab.

<figure><img src="../../.gitbook/assets/cb-wiki-settings-de.png" alt="RAG-Suche und Wiki sind gemeinsam ausgewählt. Die automatische Erstellung von Wiki-Seiten ist eingeschaltet."><figcaption><p>RAG-Suche und Wiki sind gemeinsam ausgewählt. Die automatische Erstellung von Wiki-Seiten ist eingeschaltet.</p></figcaption></figure>



| Frage im Team | Wie Company Brain hilft | Was Sie prüfen |
| --- | --- | --- |
| „Wann endet Z17?“ | **RAG** steht für *Retrieval-Augmented Generation*. Die Suche holt passende Textstellen und gibt sie dem Sprachmodell für die Antwort im [Chat](chat-with-sources.md) mit. | Öffnen Sie Z17 auf Seite 1 und lesen Sie das Feld „Gültig bis“. |
| „Was liefert Demo Nord?“ | Das **Wiki** erstellt verlinkte Themenseiten. Eine neue Kollegin kann sich über Lieferant und Produkt informieren und zu den Unterlagen wechseln. | Prüfen Sie die Details in den verlinkten Originalen. |
| „Was brauchen wir noch für diese Pumpe?“ | Der **Graph** kann Demo Nord mit P7 und P7 mit Z17 und Z18 verbinden. So entdecken Sie auch den zweiten Nachweis, wenn Sie bisher nur die Nummer Z17 kannten. | Vergleichen Sie die erkannten Beziehungen mit dem Datenblatt. Eine Verbindung kann fehlen. |

### Die Prüfung für das Team wiederverwendbar machen

Für eine einzelne Frage genügt der Chat. Damit jeder im Team bei der nächsten Pumpe auch fehlende Daten prüft, wählen Sie **Agenten → Agent erstellen**. Nennen Sie den [Agenten](agents.md) „Nachweisprüfer“, verbinden Sie ihn mit „Lieferanten“ und speichern Sie unter **Prompts** diese Anweisung.

> Nutze nur die Wissensdatenbank Lieferanten. Ermittle für das angefragte Produkt alle laut Datenblatt nötigen Nachweise. Prüfe jeden Nachweis zum angegebenen Stichtag. Liste Ablaufdaten der nächsten 30 Tage und fehlende Angaben getrennt auf. Nenne Produkt, Dokumentnummer, Befund, Quelldatei und Seite. Kennzeichne fehlende Dokumente. Erfinde kein Datum.

Wählen Sie **Nachweisprüfer** im Chat und fragen Sie „Prüfe P7 zum 1. April 2027.“ Vergleichen Sie das Ergebnis mit dieser **erwarteten Prüfliste**.

| Nachweis | Beleg | Nächster Schritt |
| --- | --- | --- |
| Z17 läuft innerhalb von 30 Tagen ab | Z17.pdf, Seite 1, gültig bis 30. April 2027 | Erneuerung für Mai anfragen |
| Z18 hat kein Enddatum | Z18.pdf, Seite 1, keine Angabe zur Gültigkeit | Gültigkeit beim Lieferanten klären. Der fehlende Wert belegt keinen Ablauf. |

### Dieselbe Prüfung jeden Montag ausführen

Öffnen Sie **Automatisierungen → Neue Automatisierung**. Tragen Sie als Aufgabe ein „Lasse den Nachweisprüfer jeden Montag um 07:00 Uhr P7 prüfen. Verwende den Tag des Laufs als Stichtag und zeige die offenen Punkte mit Quellen.“ Wählen Sie die Zeitzone des Teams und **Nur lesen**. Testen Sie den Auftrag zuerst mit **Jetzt ausführen** und prüfen Sie das Ergebnis im Verlauf, bevor Sie die [Automatisierung](automations.md) aktivieren.

Der Einkauf kann jetzt jede Woche mit den offenen Punkten beginnen. Bei einem neuen Zertifikat aktualisiert das Team die Wissensdatenbank. Die Prüfregeln bleiben beim Agenten. Wer einen Nachweis anfordert oder die Pumpe freigibt, entscheidet weiterhin das Team.

## Weitere Einführungen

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
