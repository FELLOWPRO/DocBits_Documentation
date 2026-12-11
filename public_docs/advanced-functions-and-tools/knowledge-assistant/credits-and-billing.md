# Credits und Abrechnung

Company Brain verbraucht Credits, wenn Dokumente in eine Wissensbasis importiert werden. Diese Seite erklärt, wie die Credits gezählt werden.

## Was gezählt wird

Jedes importierte Dokument verbraucht Credits nach seinen Seiten:

* **1 Seite = 1,00 Credit.**
* Ein Dokument verbraucht mindestens 1 Credit, auch wenn es weniger Seiten hat oder DocBits keine Seitenzahl lesen kann.
* DocBits übernimmt die Seitenzahl aus dem Dokument. Trägt das Dokument keine, nimmt es die Zahl der Seiten, die durch die Texterkennung gingen, und zählt sonst 1 Seite.
* Jedes importierte Dokument wird einmal gezählt. Eine wiederholte Meldung desselben Imports wird ignoriert.

Brauchte ein Dokument Texterkennung (ein Scan oder ein Foto), wird der Import unter einer eigenen Verbrauchsart gebucht, **RAG-Import mit OCR**. Heute zählen beide Arten gleich, 1,00 Credit je Seite.

<!-- Beleg: doc2-api services/rag_usage.py (origin/dev): credit_used = max(1, pages) * Multiplikator der Methode (heute 1x); Methoden RAG_IMPORT und RAG_IMPORT_OCR; App DOC_RAG; Seitenzahl aus page_count, sonst ocr_page_count, sonst 1 (usagelog/pages.go, Deckel 100000). Stand: dev. Auf main/prod von doc2-api noch nicht vorhanden, vor Veröffentlichung für prod bestätigen. -->

## Was hier nicht gezählt wird

Diese Seite betrifft den Import von Dokumenten. Eine Frage im Chat, der Lauf eines Agenten oder einer Automatisierung gehört nicht zu dieser Zählung. <!-- Verbrauch von Fragen/Läufen: nicht belegt, hier nicht behauptet. -->

## Unterorganisationen

Der Import wird für die Organisation gebucht und, wenn die Wissensbasis zu einer Unterorganisation gehört, für diese Unterorganisation.

## Beispiel

Eine Wissensbasis erhält einen Vertrag mit 12 Seiten (digitales PDF), einen gescannten Brief mit 3 Seiten und das Foto eines Lieferscheins mit 1 Seite.

| Dokument | Seiten | Art | Credits |
| --- | --- | --- | --- |
| Vertrag | 12 | Import | 12,00 |
| Gescannter Brief | 3 | Import mit OCR | 3,00 |
| Foto | 1 | Import mit OCR | 1,00 |

Die drei Importe verbrauchen 16,00 Credits.

## Den Verbrauch niedrig halten

* Laden Sie nur Dokumente hoch, die in die Wissensbasis gehören. Eine Beschreibung der Wissensbasis, die sagt, was nicht hineingehört, hilft Ihren Kolleginnen und Kollegen.
* Ein Dokument, das erneut hochgeladen wird, wird abgelehnt und verbraucht keine Credits noch einmal.
* Der Wissensgraph und andere optionale Funktionen machen beim Lesen der Dokumente zusätzliche Modellaufrufe. Siehe [Wissensgraph](knowledge-graph.md).

<!-- Abschnitt "Wo der Verbrauch sichtbar ist" bewusst weggelassen: Anzeige der App DOC_RAG in der Verbrauchsübersicht (/credits/consumption) nicht geprüft. -->
