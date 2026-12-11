# Credits en facturering

Company Brain gebruikt credits wanneer documenten in een kennisbank worden geïmporteerd. Deze pagina legt uit hoe de credits worden geteld.

## Wat wordt geteld

Elk geïmporteerd document gebruikt credits op basis van zijn pagina's:

* **1 pagina = 1,00 credit.**
* Een document gebruikt minstens 1 credit, ook als het minder pagina's heeft of DocBits geen paginatal kan lezen.
* DocBits neemt het paginatal uit het document. Heeft het document er geen, dan gebruikt DocBits het aantal pagina's dat door tekstherkenning is gegaan, en anders telt het 1 pagina.
* Elk geïmporteerd document wordt één keer geteld. Een herhaalde melding van dezelfde import wordt genegeerd.

Had een document tekstherkenning nodig (een scan of een foto), dan wordt de import onder een eigen gebruiksmethode geboekt, **RAG import with OCR**. Vandaag tellen beide methoden hetzelfde: 1,00 credit per pagina.

<!-- Beleg: doc2-api services/rag_usage.py (origin/dev): credit_used = max(1, pages) * Multiplikator der Methode (heute 1x); Methoden RAG_IMPORT und RAG_IMPORT_OCR; App DOC_RAG; Seitenzahl aus page_count, sonst ocr_page_count, sonst 1 (usagelog/pages.go, Deckel 100000). Stand: dev. Auf main/prod von doc2-api noch nicht vorhanden, vor Veröffentlichung für prod bestätigen. -->

## Wat hier niet wordt geteld

Deze pagina gaat over het importeren van documenten. Een vraag stellen in Chat, een agent of een automatisering uitvoeren valt niet onder deze telling. <!-- Verbrauch von Fragen/Läufen: nicht belegt, hier nicht behauptet. -->

## Suborganisaties

De import wordt geboekt voor de organisatie en, als de kennisbank bij een suborganisatie hoort, voor die suborganisatie.

## Voorbeeld

Een kennisbank ontvangt een contract van 12 pagina's (digitale PDF), een gescande brief van 3 pagina's en een foto van 1 pagina van een pakbon.

| Document | Pagina's | Methode | Credits |
| --- | --- | --- | --- |
| Contract | 12 | Import | 12,00 |
| Gescande brief | 3 | Import met OCR | 3,00 |
| Foto | 1 | Import met OCR | 1,00 |

De drie imports gebruiken 16,00 credits.

## Het verbruik laag houden

* Upload alleen documenten die in de kennisbank thuishoren. Een beschrijving van de kennisbank die zegt wat er niet in hoort, helpt uw collega's.
* Een document dat opnieuw wordt geüpload, wordt geweigerd en gebruikt niet opnieuw credits.
* De kennisgrafiek en andere optionele functies doen extra modelaanroepen terwijl documenten worden gelezen. Zie [Kennisgrafiek](knowledge-graph.md).

<!-- Abschnitt "Wo der Verbrauch sichtbar ist" bewusst weggelassen: Anzeige der App DOC_RAG in der Verbrauchsübersicht (/credits/consumption) nicht geprüft. -->
