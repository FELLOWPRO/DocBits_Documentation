# Créditos e faturação

O Company Brain utiliza créditos quando os documentos são importados para uma base de conhecimento. Esta página explica como os créditos são contados.

## O que é contado

Cada documento importado utiliza créditos consoante as suas páginas:

* **1 página = 1,00 crédito.**
* Um documento utiliza pelo menos 1 crédito, mesmo que tenha menos páginas ou que o DocBits não consiga ler o número de páginas.
* O DocBits toma o número de páginas do documento. Se o documento não o indicar, usa o número de páginas que passaram pelo reconhecimento de texto e, na falta disso, conta 1 página.
* Cada documento importado é contado uma vez. Um novo registo da mesma importação é ignorado.

Se um documento precisou de reconhecimento de texto (uma digitalização ou uma fotografia), a importação é registada com o seu próprio método de utilização, **RAG import with OCR**. Atualmente, os dois métodos contam o mesmo, 1,00 crédito por página.

<!-- Beleg: doc2-api services/rag_usage.py (origin/dev): credit_used = max(1, pages) * Multiplikator der Methode (heute 1x); Methoden RAG_IMPORT und RAG_IMPORT_OCR; App DOC_RAG; Seitenzahl aus page_count, sonst ocr_page_count, sonst 1 (usagelog/pages.go, Deckel 100000). Stand: dev. Auf main/prod von doc2-api noch nicht vorhanden, vor Veröffentlichung für prod bestätigen. -->

## O que não é contado aqui

Esta página trata da importação de documentos. Fazer uma pergunta no Chat ou executar um agente ou uma automação não faz parte desta contagem. <!-- Verbrauch von Fragen/Läufen: nicht belegt, hier nicht behauptet. -->

## Suborganizações

A importação é registada para a organização e, quando a base de conhecimento pertence a uma suborganização, para essa suborganização.

## Exemplo

Uma base de conhecimento recebe um contrato de 12 páginas (PDF digital), uma carta digitalizada de 3 páginas e a fotografia de 1 página de uma guia de remessa.

| Documento | Páginas | Método | Créditos |
| --- | --- | --- | --- |
| Contrato | 12 | Importação | 12,00 |
| Carta digitalizada | 3 | Importação com OCR | 3,00 |
| Fotografia | 1 | Importação com OCR | 1,00 |

As três importações utilizam 16,00 créditos.

## Manter o consumo baixo

* Carregue apenas documentos que pertençam à base de conhecimento. Uma descrição da base de conhecimento que diga o que não pertence ajuda os seus colegas.
* Um documento carregado de novo é rejeitado e não volta a utilizar créditos.
* O grafo de conhecimento e outras funções opcionais fazem chamadas adicionais ao modelo enquanto os documentos são lidos. Consulte [Grafo de conhecimento](knowledge-graph.md).

<!-- Abschnitt "Wo der Verbrauch sichtbar ist" bewusst weggelassen: Anzeige der App DOC_RAG in der Verbrauchsübersicht (/credits/consumption) nicht geprüft. -->
