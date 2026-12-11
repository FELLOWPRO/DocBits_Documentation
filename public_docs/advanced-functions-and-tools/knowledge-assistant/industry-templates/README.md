# Branchenvorlagen

**Kann der Techniker am Freitag kommen?** Die Kopie der Ersatzteilliste nennt drei Tage Lieferzeit, das Original nennt 18. Im Chat fragen Sie einmal nach der Teilenummer und öffnen beide Quellen. Der Einkauf kann gezielt beim Lieferanten nachfragen, bevor der Service einen Termin zusagt.

[Vom Chat zur Wochenliste mit RAG, Wiki, Graph und eigenem Agenten – Film und drei Übungsdateien](../README.md)

[Einstieg und neun Branchenfilme mit deutschen Untertiteln ansehen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-series/v3/de.html)

## Vom Einzelfall zur regelmäßigen Prüfung

1. **Unterlagen auswählen.** Ein Administrator aktiviert unter **Company Brain → Einstellungen → Organisation → Branchenvorlagen** die passende Vorlage. Sie erhalten drei Agenten und drei leere Wissensdatenbanken. Alternativ [legen Sie eine eigene Wissensdatenbank an](../set-up-a-knowledge-base.md). Geben Sie ihr einen Namen wie „Service Nord“ und wählen Sie unter **Erweitert** den Typ **Dokumentenbasiert**. Laden Sie beispielsweise Ersatzteillisten, Wartungspläne und Serviceberichte hoch.
2. **Die passende Suche wählen.** Für eine einzelne Lieferzeit reicht die Textsuche. Ein **Wiki** fasst Themen auf verlinkten Seiten zusammen. Wenn Sie wissen möchten, welche Berichte zu welcher Maschine gehören, kann ein separat aktivierter [Wissensgraph](../knowledge-graph.md) die Verbindungen zeigen. Prüfen Sie die Zuordnung im Original.
3. **Im [Chat](../chat-with-sources.md) nachfragen.** Wählen Sie die Wissensdatenbank aus, sobald die Dateien verarbeitet sind. Fragen Sie zum Beispiel „Welche Lieferzeiten nennen die Listen für ET-2607-2048? Zeige mir beide Fundstellen.“ Öffnen Sie die Belege und vergleichen Sie Artikelnummer und Dokumentstand.
4. **Eine wiederkehrende Aufgabe festlegen.** Verbinden Sie einen [Agenten](../agents.md) mit der Wissensdatenbank. Geben Sie ihm die Anweisung „Vergleiche die Lieferzeiten pro Teilenummer. Nenne beide Quellen und markiere fehlende Angaben.“ Im Chat kann das ganze berechtigte Team diesen Agenten für weitere Teile auswählen.
5. **Regelmäßige Prüfungen planen.** Soll das Team jede Woche erfahren, welche Servicevereinbarungen bald enden? Testen Sie die pausierte [Automatisierung](../automations.md) zuerst mit bekannten Fristen. Prüfen Sie das Ergebnis im Verlauf, bevor Sie den Zeitplan aktivieren.

## Wählen Sie Ihre Branche

{% hint style="info" %}
Alle Beispiele verwenden fiktive Dokumente. Der Film zu Recht und Verträgen zeigt, welche Antwort bei einem unbefristeten Vertrag zu erwarten ist.
{% endhint %}

<figure><img src="../../../.gitbook/assets/cb-templates-de.png" alt="Bereich Branchenvorlagen mit neun Vorlagenkarten, jeweils mit drei Agenten und drei Wissensbasen"><figcaption><p>Die neun Branchenvorlagen unter Company Brain, Einstellungen, Organisation.</p></figcaption></figure>

| Branche | Typische Dokumente | Film mit Untertiteln |
| --- | --- | --- |
| [Bau, Gebäude und Energie](construction.md) | Bauverträge, Nachträge, Bautagebücher, Energieausweise | [Zwei Vertragsstrafen für denselben Tag?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-construction/v2/de.html) |
| [Handel](trade.md) | Lieferverträge, Artikelstammdaten, Reklamationen, Lieferantenzertifikate | [Wie können bei zehn Kartons 390 Stück fehlen?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-trade/v2/de.html) |
| [Lebensmittel und Getränke](food.md) | Lieferantenzertifikate, Spezifikationen, CCP-Protokolle, Wareneingänge | [97,5 oder 78,6 Prozent im Audit?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-food/v2/de.html) |
| [Transport, Zoll und Luftfahrtteile](transport.md) | Frachtbriefe, Zollanmeldungen, Freigabebescheinigungen | [Zwei Wörter im Frachtbrief](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-transport/v2/de.html) |
| [Maschinen- und Anlagenbau](mechanical-engineering.md) | Wartungspläne, Ersatzteillisten, Lieferantenvereinbarungen | [Drei oder 18 Tage Lieferzeit?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-mechanical-engineering/v2/de.html) |
| [Elektro und Industriegüter](electrical.md) | Prüfzeugnisse, Garantiebedingungen, Serviceberichte | [Gleiche Schmelze, zwei Messwerte](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-electrical/v2/de.html) |
| [Recht und Verträge](legal-and-contracts.md) | Verträge und Nachträge, Kündigungen, Vertragsmuster, Richtlinien | [Wann bleibt die Frist leer?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-legal-and-contracts/v2/de.html) |
| [Chemie](chemicals.md) | Sicherheitsdatenblätter, Chargenzertifikate, Prüfberichte, Spezifikationen | [Dieselbe Charge, fast 50 % mehr Wasser?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-chemicals/v2/de.html) |
| [Life Sciences](life-sciences.md) | Auditberichte, Qualitätsvereinbarungen, Leitlinienauszüge, Lieferantendokumente | [Als gültig markiert und doch abgelaufen?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-life-sciences/v2/de.html) |

## Was alle Vorlagen gemeinsam haben

* **Aus, bis Sie sie einschalten.** Nur Administratoren sehen den Reiter **Organisation** mit den **Branchenvorlagen**. Beim Ausschalten einer Vorlage verschwinden die Agenten; Wissensdatenbanken und Dokumente bleiben, und beim erneuten Einschalten entstehen keine Duplikate.
* **Quellen prüfen.** Öffnen Sie die Fundstellen in der Vorschau. Fehlt ein Beleg, lassen Sie die Frage offen und prüfen Sie, ob alle relevanten Unterlagen vorliegen.
* **Ihre eigenen Dokumente.** Vorlagen kommen mit leeren Wissensdatenbanken. Es wird nichts für Sie befüllt.
* **Wochenübersicht.** Ein Assistent je Vorlage kann zusammenstellen, was bald abläuft. Sie ist standardmäßig aus und liefert ihr Ergebnis in den Verlauf des Assistenten, nicht per E-Mail. Siehe [Aufgaben und wo Sie sie finden](../tasks-and-where-to-find-them.md#wochenübersicht-automatisierungen).

## Einen Pilot planen

Um herauszufinden, wie gut eine Vorlage für Sie funktioniert, laden Sie 30 bis 50 eigene Dokumente zu einem Prozess hoch, bei dem ein fehlender oder falscher Beleg Geld, eine Frist oder ein Audit kostet. Stellen Sie zehn Fragen, deren Antwort Sie kennen, und zwei zu Informationen, die es nicht gibt. Vergleichen Sie dann, wie lange eine Antwort mit Beleg dauert und wie viele Antworten Sie nach dem Öffnen der Quelle bestätigen.
