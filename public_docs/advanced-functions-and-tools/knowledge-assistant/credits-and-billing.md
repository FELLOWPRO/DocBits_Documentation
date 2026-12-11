# Crédits et facturation

Company Brain utilise des crédits lorsque des documents sont importés dans une base de connaissances. Cette page explique comment les crédits sont comptés.

## Ce qui est compté

Chaque document importé utilise des crédits selon son nombre de pages :

* **1 page = 1,00 crédit.**
* Un document utilise au moins 1 crédit, même s'il compte moins de pages ou si DocBits ne peut pas lire le nombre de pages.
* DocBits reprend le nombre de pages du document. Si le document n'en indique aucun, il utilise le nombre de pages passées par la reconnaissance de texte, et sinon il compte 1 page.
* Chaque document importé est compté une fois. Un nouveau signalement du même import est ignoré.

Si un document a nécessité une reconnaissance de texte (une numérisation ou une photo), l'import est comptabilisé sous sa propre méthode d'utilisation, **RAG import with OCR**. Aujourd'hui, les deux méthodes comptent de la même manière, 1,00 crédit par page.

<!-- Beleg: doc2-api services/rag_usage.py (origin/dev): credit_used = max(1, pages) * Multiplikator der Methode (heute 1x); Methoden RAG_IMPORT und RAG_IMPORT_OCR; App DOC_RAG; Seitenzahl aus page_count, sonst ocr_page_count, sonst 1 (usagelog/pages.go, Deckel 100000). Stand: dev. Auf main/prod von doc2-api noch nicht vorhanden, vor Veröffentlichung für prod bestätigen. -->

## Ce qui n'est pas compté ici

Cette page porte sur l'import de documents. Poser une question dans Chat, exécuter un agent ou une automatisation ne fait pas partie de ce comptage. <!-- Verbrauch von Fragen/Läufen: nicht belegt, hier nicht behauptet. -->

## Sous-organisations

L'import est comptabilisé pour l'organisation et, lorsque la base de connaissances appartient à une sous-organisation, pour cette sous-organisation.

## Exemple

Une base de connaissances reçoit un contrat de 12 pages (PDF numérique), une lettre numérisée de 3 pages et la photo d'une page d'un bon de livraison.

| Document | Pages | Méthode | Crédits |
| --- | --- | --- | --- |
| Contrat | 12 | Import | 12,00 |
| Lettre numérisée | 3 | Import avec OCR | 3,00 |
| Photo | 1 | Import avec OCR | 1,00 |

Les trois imports utilisent 16,00 crédits.

## Limiter la consommation

* Téléversez uniquement les documents qui ont leur place dans la base de connaissances. Une description de la base de connaissances qui indique ce qui n'y a pas sa place aide vos collègues.
* Un document téléversé une seconde fois est rejeté et n'utilise pas de crédits supplémentaires.
* Le graphe de connaissances et d'autres fonctions facultatives effectuent des appels de modèle supplémentaires pendant la lecture des documents. Voir [Graphe de connaissances](knowledge-graph.md).

<!-- Abschnitt "Wo der Verbrauch sichtbar ist" bewusst weggelassen: Anzeige der App DOC_RAG in der Verbrauchsübersicht (/credits/consumption) nicht geprüft. -->
