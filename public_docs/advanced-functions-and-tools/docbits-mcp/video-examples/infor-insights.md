---
description: DocBits mit Claude verbinden, um Fragen zu den synchronisierten ERP-Daten zu stellen, Aufträge mit Lieferungen und Rechnungen zu vergleichen und Diagramme und Berichte zu erstellen.
---

# Ihre ERP-Daten in Claude

Claude bitten, Bestelltes, Geliefertes und in Rechnung Gestelltes zu vergleichen. Claude nutzt die nach DocBits synchronisierten ERP-Datensätze, sodass sich eine Mengenabweichung nachverfolgen, nach den Quelldokumenten fragen und das Ergebnis in ein Diagramm überführen lässt.

## DocBits mit Claude verbinden

1. DocBits MCP in Claude als benutzerdefinierten Connector hinzufügen. [Quick Connect](../quick-connect.md) listet den Endpoint für Region und Umgebung. Bei einem Firmen-Claude-Konto muss der Connector möglicherweise zuerst von der Administration hinzugefügt werden.
2. Mit dem eigenen DocBits-Login verbinden und den Zugriff genehmigen.
3. Einen neuen Chat mit aktiviertem DocBits-Connector starten. Claude fragen, welche Daten gelesen werden können, und dann eine Frage zu einer bekannten Bestellung ausprobieren.

Claude verwendet die Berechtigungen des eigenen DocBits-Kontos. Abfragbar sind die ERP-Datensätze, die in DocBits verfügbar sind.

## ERP-Insights · London

Mit einer Bestellung beginnen und Claude bitten, sie mit den Lieferscheinen und Rechnungen abzugleichen. Jede Abweichung lässt sich im selben Gespräch nachverfolgen, einschließlich der Frage, welche Dokumente verwendet wurden.

*Videosprache · Englisch*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.mp4" %}

[Videoplayer mit englischen Untertiteln öffnen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.html)

> Vergleiche Bestellung [Nummer] mit den zugehörigen Lieferscheinen und Rechnungen. Zeige die Mengen für jede Position in einem Diagramm und erkläre alle Abweichungen. Halte unterschiedliche Einheiten getrennt und liste die verglichenen Dokumente auf.

## Nach wiederkehrenden Lieferantenproblemen suchen

Auch nach einem Muster über mehrere Bestellungen hinweg lässt sich fragen:

> Welche Lieferanten haben wiederholt weniger geliefert als bestellt? Vergleiche die Bestellungen mit den Lieferaufzeichnungen und Rechnungen. Zeige die Abweichungen je Lieferant und liste die Datensätze auf, die ich prüfen sollte.

Wenn die Datensätze vereinbarte Liefertermine und tatsächliche Wareneingangsdaten enthalten, lässt sich Folgendes ausprobieren:

> Welche Lieferanten haben nach dem vereinbarten Termin geliefert? Zeige die verspäteten Lieferungen in einem Diagramm. Liste alle Datensätze auf, bei denen Terminangaben fehlen, damit ich weiß, was du nicht prüfen konntest.

## Infor-Insights und Morgenbriefings: Erklärvideo

*Videosprache · Englisch*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.mp4" %}

[Videoplayer öffnen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.html)

## Diese Frage ausprobieren

> Welche Infor-Exportprobleme sollte ich zuerst ansehen? Gruppiere die in DocBits gespeicherten Antworten nach Ursache und zeige sie in einem Diagramm. Sag mir, was als Nächstes zu tun ist, und gib an, wann die Daten erfasst wurden.

Vor dem Handeln auf Basis des Ergebnisses prüfen, wann die Daten zuletzt erfasst oder synchronisiert wurden.

## Das Briefing zur Routine machen

Sobald ein Bericht den Erwartungen entspricht, lassen sich dieselben Fragen für ein tägliches Briefing verwenden:

> Erstelle an Werktagen um 08:00 in [Zeitzone] ein Briefing. Nimm Mengenabweichungen, nachprüfbare verspätete Lieferungen und die Rechnungen auf, die ich zuerst prüfen sollte. Füge Diagramme hinzu und liste die Dokumente hinter jedem Problem auf.

Zum Einrichten [Claude's scheduled tasks](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) in einem unterstützten Cowork- oder Claude-Konto verwenden. Vor dem Speichern den vorgeschlagenen Zeitplan, die Zeitzone und den DocBits-Zugriff prüfen. 08:00 ist die geplante Startzeit; der fertige Bericht kann später eintreffen.

## Weiter in der Dokumentation

- [Prompts für Analytics und Reporting](../examples.md#analytics-and-reporting)
- [DocBits MCP verbinden](../setup-and-configuration.md)
- [Alle Video-Beispiele ansehen](README.md)
