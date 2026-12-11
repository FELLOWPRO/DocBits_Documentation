# Créditos y facturación

Company Brain consume créditos cuando se importan documentos en una base de conocimiento. Esta página explica cómo se cuentan.

## Qué se cuenta

Cada documento importado consume créditos según sus páginas:

* **1 página = 1,00 crédito.**
* Un documento consume al menos 1 crédito, aunque tenga menos páginas o DocBits no pueda leer el número de páginas.
* DocBits toma el número de páginas del documento. Si el documento no lo indica, usa el número de páginas que pasaron por el reconocimiento de texto y, si tampoco hay ese dato, cuenta 1 página.
* Cada documento importado se cuenta una sola vez. Un aviso repetido de la misma importación se ignora.

Si un documento necesitó reconocimiento de texto (un escaneo o una foto), la importación se contabiliza con su propio método de uso, **RAG import with OCR**. Hoy ambos métodos cuentan igual: 1,00 crédito por página.

<!-- Beleg: doc2-api services/rag_usage.py (origin/dev): credit_used = max(1, pages) * Multiplikator der Methode (heute 1x); Methoden RAG_IMPORT und RAG_IMPORT_OCR; App DOC_RAG; Seitenzahl aus page_count, sonst ocr_page_count, sonst 1 (usagelog/pages.go, Deckel 100000). Stand: dev. Auf main/prod von doc2-api noch nicht vorhanden, vor Veröffentlichung für prod bestätigen. -->

## Qué no se cuenta aquí

Esta página trata la importación de documentos. Hacer una pregunta en el Chat o ejecutar un agente o una automatización no forma parte de este recuento. <!-- Verbrauch von Fragen/Läufen: nicht belegt, hier nicht behauptet. -->

## Suborganizaciones

La importación se contabiliza para la organización y, cuando la base de conocimiento pertenece a una suborganización, para esa suborganización.

## Ejemplo

Una base de conocimiento recibe un contrato de 12 páginas (PDF digital), una carta escaneada de 3 páginas y la foto de 1 página de un albarán.

| Documento | Páginas | Método | Créditos |
| --- | --- | --- | --- |
| Contrato | 12 | Import | 12,00 |
| Carta escaneada | 3 | Import with OCR | 3,00 |
| Foto | 1 | Import with OCR | 1,00 |

Las tres importaciones consumen 16,00 créditos.

## Mantener bajo el consumo

* Carga solo documentos que pertenezcan a la base de conocimiento. Una descripción de la base de conocimiento que diga qué no debe incluirse ayuda a tus compañeros.
* Un documento que se carga de nuevo se rechaza y no vuelve a consumir créditos.
* El grafo de conocimiento y otras funciones opcionales hacen llamadas adicionales al modelo mientras se leen los documentos. Consulta [Grafo de conocimiento](knowledge-graph.md).

<!-- Abschnitt "Wo der Verbrauch sichtbar ist" bewusst weggelassen: Anzeige der App DOC_RAG in der Verbrauchsübersicht (/credits/consumption) nicht geprüft. -->
